# %% [0] M9 - Conditional recall audit of undetected spec lines
#   Data:        specs.jsonl + frozen accessibility_requirements.csv
#   Criterion:   Nonempty lines in specs with >=1 CSV detection; seed 42
#   Limitation:  Specs with zero detections are OUTSIDE this sampling frame
# =====================================================================
"""Stream the corpus and reservoir-sample negatives by tool, without new terms."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import random

import pandas as pd

from extract_accessibility import ACCESSIBILITY_PATTERNS, SPECS_JSONL, extract_lines, has_vocab
from m9_analysis import (DATA, HERE, KEY, SEED, allocate, check_output, file_sha,
                         load_positive_frame, write_sample)


def detected(text):
    """Reproduce the ACTUAL extractor, including its frozen fast prefilter."""
    return has_vocab(text) and any(p.search(text) for _, _, p in ACCESSIBILITY_PATTERNS)


def collect(jsonl, positives, size):
    if size <= 0:
        raise ValueError("Sample size must be positive.")
    expected = {(str(r.file_url_sha16), int(r.line_number)): r.requirement_text
                for r in positives.itertuples()}
    tools = positives.groupby("file_url_sha16").spec_tool.agg(set)
    if any(len(value) != 1 for value in tools):
        raise ValueError("A spec has conflicting tools.")
    tools = {key: next(iter(value)) for key, value in tools.items()}
    seen_specs, seen_positives = set(), set()
    reservoirs, counts = defaultdict(list), Counter()
    capacity = max(2, size)
    rngs = {}
    digest = hashlib.sha256()
    with Path(jsonl).open("rb") as stream:
        for raw in stream:
            digest.update(raw)
            rec = json.loads(raw)
            key = rec.get("file_url_sha16")
            if key not in tools:
                continue
            if key in seen_specs:
                raise ValueError(f"Duplicate eligible spec in JSONL: {key}")
            seen_specs.add(key)
            tool = tools[key]
            if str(rec.get("spec_tool", "")) != tool:
                raise ValueError(f"Tool disagreement for {key}")
            if tool not in rngs:
                stable_seed = int.from_bytes(hashlib.sha256(f"{SEED}|{tool}".encode()).digest()[:8], "big")
                rngs[tool] = random.Random(stable_seed)
            lines = list(extract_lines(rec.get("content") or ""))
            for line_number, text in lines:
                identity = (key, line_number)
                hit = detected(text)
                if identity in expected:
                    if not hit or expected[identity] != text:
                        raise ValueError(f"CSV/text/detector mismatch: {identity}")
                    seen_positives.add(identity)
                    continue
                if hit:
                    raise ValueError(f"Detection absent from CSV: {identity}")
                counts[tool] += 1
                # Algorithm R retains an SRS reservoir of up to the target per tool.
                slot = counts[tool] - 1 if counts[tool] <= capacity else rngs[tool].randrange(counts[tool])
                if slot >= capacity:
                    continue
                row = {"file_url_sha16": key, "repo_name": rec.get("repo_name", ""),
                       "file_path": rec.get("file_path", ""), "spec_tool": tool,
                       "spec_role": rec.get("spec_role", ""), "line_number": line_number,
                       "requirement_text": text, "matched_categories": "", "matched_terms": "",
                       "stratum": tool}
                if counts[tool] <= capacity:
                    reservoirs[tool].append(row)
                else:
                    reservoirs[tool][slot] = row
    if seen_positives != set(expected) or seen_specs != set(tools):
        raise ValueError("Not all CSV-positive specs/lines were found in JSONL.")
    quotas = allocate(counts, size)
    rows = []
    for tool in sorted(quotas):
        # An SRS subsample of an SRS reservoir is still SRS from its population.
        rows.extend(rngs[tool].sample(reservoirs[tool], quotas[tool]))
    sample = pd.DataFrame(rows).sort_values(["stratum"] + KEY)
    return sample, dict(counts), digest.hexdigest(), len(seen_specs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DATA / "accessibility_requirements.csv")
    parser.add_argument("--jsonl", type=Path, default=Path(SPECS_JSONL))
    parser.add_argument("--output", type=Path, default=DATA / "m9_recall_sample.csv")
    parser.add_argument("--tool", default="openspec")
    parser.add_argument("--size", type=int, default=200)
    args = parser.parse_args()
    check_output(args.output)
    positives = load_positive_frame(args.source, args.tool)
    sample, counts, sha, specs = collect(args.jsonl, positives, args.size)
    write_sample(sample, counts, args.output, {
        "kind": "conditional_recall", "scope": args.tool.lower(), "requested_n": args.size,
        "positive_source": str(args.source.resolve()),
        "positive_source_sha256": file_sha(args.source),
        "extractor_sha256": file_sha(HERE / "extract_accessibility.py"),
        "jsonl_source": str(args.jsonl.resolve()), "jsonl_sha256": sha,
        "positive_population_n": len(positives), "eligible_specs": specs,
        "sampling": "Nonempty undetected lines; tool-stratified SRS without replacement via reservoir",
        "limitation": "Conditional on specs with >=1 detected line; NOT global recall",
    })


if __name__ == "__main__":
    main()