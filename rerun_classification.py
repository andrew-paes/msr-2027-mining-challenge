"""Auditable rerun of the preserved repository sample, without replacing history.

python rerun_classification.py --output-dir data/classification_checked_20261211
Each command is captured in evidence.jsonl; errors have no historical category.
Existing clones are inspected without fetch, checkout or modification. New clones
use a separate bare cache. This is a new recovery, not a historical snapshot.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import subprocess
from datetime import datetime, timezone

import pandas as pd

import clone_classify as cc


KEY = ["repo_name", "code_path", "artifact_path", "anchor_sha"]


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def classify_reference(clf, row):
    """Retain the existing rule order and basename override; isolate failures."""
    start = len(clf.commands)
    result = {key: row[key] for key in KEY}
    result.update(status="ok", classification="", alt_path="", error="")
    try:
        category = clf.classify(row["code_path"], row["artifact_path"], row["anchor_sha"])
        if category in ("never", "deleted_before_anchor", "other"):
            alt = clf.basename_match(row["code_path"], row["anchor_sha"])
            if alt:
                category = "alternative_path"
                result["alt_path"] = alt
        result["classification"] = category
    except cc.GitCommandError as exc:
        result.update(status="error", error=str(exc))
    except (ValueError, IndexError) as exc:
        result.update(status="error", error=f"parse_error: {exc}")
    return result, clf.commands[start:]


def process_repo(repo, refs, roots, cache, clone_timeout):
    slug = repo.replace("/", "__")
    acquisition = []
    directory = None
    for candidate in [root / slug for root in roots] + [cache / slug]:
        if candidate.exists():
            try:
                cc.git(candidate, "rev-parse", "--git-dir", audit=acquisition)
                directory = candidate
                break
            except cc.GitCommandError:
                continue
    if directory is None:
        # Never delete an incomplete previous acquisition automatically.
        candidate = cache / slug
        if candidate.exists():
            acquisition.append({"status": "cache_conflict", "args": [],
                                "stderr": "Existing cache is not a usable repository"})
        else:
            command = ["git", "-c", "core.longpaths=true", "clone", "--bare", "--quiet",
                       f"https://github.com/{repo}.git", str(candidate)]
            env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never")
            try:
                done = subprocess.run(command, capture_output=True, text=True,
                                      encoding="utf-8", errors="replace",
                                      timeout=clone_timeout, env=env)
                acquisition.append({"args": command[1:-1], "returncode": done.returncode,
                                    "stdout": done.stdout, "stderr": done.stderr,
                                    "status": "ok" if done.returncode == 0 else "nonzero_exit"})
                if done.returncode == 0:
                    directory = candidate
            except subprocess.TimeoutExpired:
                acquisition.append({"args": command[1:-1], "status": "timeout",
                                    "stderr": f"Clone exceeded {clone_timeout} seconds"})
            except OSError as exc:
                acquisition.append({"args": command[1:-1], "status": "os_error", "stderr": str(exc)})
    evidence = [{"repo_name": repo, "stage": "acquisition", "commands": acquisition}]
    results = []
    if directory is None:
        for row in refs:
            result = {key: row[key] for key in KEY}
            result.update(status="error", classification="", alt_path="",
                          error="repository_recovery_failed")
            results.append(result)
        return results, evidence
    clf = cc.Classifier(str(directory))
    # Preserve ref identities so a later run cannot silently claim the same history.
    try:
        state = cc.git(directory, "show-ref", audit=acquisition)
        evidence.append({"repo_name": repo, "stage": "recovered_refs", "refs": state})
    except cc.GitCommandError:
        pass  # Individual required classification queries remain authoritative.
    for row in refs:
        result, commands = classify_reference(clf, row)
        results.append(result)
        evidence.append({**{key: row[key] for key in KEY}, "stage": "classification",
                         "commands": commands, "result": result})
    return results, evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, default=cc.HERE.parent / "checked-classification-clones")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--clone-timeout", type=int, default=180)
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=False)
    args.cache_dir.mkdir(parents=True, exist_ok=True)
    inputs = [cc.FRAME_CSV, cc.SAMPLE_CSV, cc.TAXONOMY, cc.OUT_CSV]
    hashes = {p.name: sha256(p) for p in inputs}
    sample = pd.read_csv(cc.SAMPLE_CSV)
    tax = pd.read_csv(cc.TAXONOMY)
    eligible = tax[(tax["shape"] == "relative_ext") & tax.repo_name.isin(sample.repo_name)]
    roots = [cc.CLONE_DIR, cc.HERE.parent / "phase3-clones", cc.HERE.parent / "m8-audit-cache"]
    started = datetime.now(timezone.utc).isoformat()
    rows = []
    with (output / "evidence.jsonl").open("w", encoding="utf-8") as log:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            futures = {executor.submit(process_repo, repo,
                       eligible[eligible.repo_name == repo].to_dict("records"),
                       roots, args.cache_dir, args.clone_timeout): repo for repo in sample.repo_name}
            for i, future in enumerate(as_completed(futures), 1):
                results, evidence = future.result()
                rows.extend(results)
                for record in evidence:
                    log.write(json.dumps(record, ensure_ascii=False) + "\n")
                log.flush()
                print(f"{i}/{len(sample)} {futures[future]}: {len(results)} references, "
                      f"{sum(r['status'] == 'error' for r in results)} errors", flush=True)
    full = pd.DataFrame(rows).merge(sample[["repo_name", "star_bucket"]], on="repo_name", validate="many_to_one")
    full = full.sort_values(KEY, kind="stable")
    full.to_csv(output / "reference_status.csv", index=False)
    good = full[full.status == "ok"]
    good.to_csv(output / "classification_results.csv", index=False)
    old = pd.read_csv(cc.OUT_CSV, keep_default_na=False)
    # Occurrence ordinal prevents repeated references from creating a Cartesian join.
    before = old.assign(occurrence=old.groupby(KEY).cumcount())
    after = full.assign(occurrence=full.groupby(KEY).cumcount())
    comparison = before.merge(after, on=KEY + ["occurrence"], how="outer",
                              suffixes=("_historical", "_checked"), indicator=True,
                              validate="one_to_one")
    comparison.to_csv(output / "comparison.csv", index=False)
    assert len(full) == len(eligible)
    assert all(sha256(p) == hashes[p.name] for p in inputs)
    summary = {"started_utc": started, "finished_utc": datetime.now(timezone.utc).isoformat(),
               "input_sha256": hashes, "script_sha256": {p.name: sha256(p) for p in [Path(__file__), Path(cc.__file__)]},
               "git_version": subprocess.run(["git", "--version"], capture_output=True, text=True, check=True).stdout.strip(),
               "selected_repositories": len(sample), "attempted_references": len(full),
               "successful_repositories": int(good.repo_name.nunique()),
               "successful_references": len(good), "error_references": int((full.status == "error").sum()),
               "categories": {k: int(v) for k, v in good.classification.value_counts().items()},
               "coverage_by_stratum": full.groupby("star_bucket").apply(
                   lambda x: {"attempted": len(x), "ok": int((x.status == "ok").sum()),
                              "repositories_ok": int(x[x.status == "ok"].repo_name.nunique())},
                   include_groups=False).to_dict(),
               "comparison": json.loads(comparison.groupby(
                   ["_merge", "classification_historical", "classification_checked"],
                   observed=True, dropna=False).size().reset_index(name="references").to_json(orient="records")),
               "caution": "Recovered histories are mutable. Changes cannot be attributed solely to exit-status handling. No independent human validation."}
    (output / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()