# %% [0] M9 - Human validation of the frozen accessibility vocabulary
#   Question:    How precise is detection, and what is conditional recall?
#   Data:        Human-coded spec lines and frozen sampling manifests
#   Criterion:   Weighted precision; conditional TP / (TP + FN)
#   Decision:    >= .80 proceed; >= .60 and < .80 tighten and redraw;
#                < .60 rethink. Fixed BEFORE sampling or reading labels.
#   Limitation:  Recall excludes specs with zero vocabulary detections.
# =====================================================================
"""Shared sampling utilities and human-label analysis, without new dependencies.

Wilson intervals describe binomial proportions within strata. Weighted aggregates
and recall use propagated, Bonferroni-adjusted Wilson bounds, NOT a Wilson interval
on estimated population counts. These are approximate conservative envelopes;
they ignore finite-population corrections and do not model spec/repo clustering.
"""
import argparse
import hashlib
import json
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
SEED = 42
CATEGORIES = (
    "compliance", "assistive_technology", "interaction", "visual", "media",
    "semantic", "motor_cognitive", "general",
)
HUMAN_COLUMNS = ("label", "comment", "human_categories", "label_2", "comment_2")
KEY = ["file_url_sha16", "line_number"]


def decision(precision):
    """Apply the prospectively fixed rule to the unrounded weighted estimate."""
    if not 0 <= precision <= 1:
        raise ValueError("Precision must be between zero and one.")
    if precision >= 0.80:
        return "PROCEED with the current vocabulary"
    if precision >= 0.60:
        return "TIGHTEN the worst categories and draw a new validation sample"
    return "RETHINK the vocabulary"


def file_sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def payload_sha(frame):
    """Freeze machine fields while permitting human edits and row reordering."""
    columns = sorted(set(frame.columns) - set(HUMAN_COLUMNS))
    records = frame[columns].fillna("").astype(str).to_dict("records")
    records.sort(key=lambda r: (r["file_url_sha16"], int(r["line_number"])))
    return hashlib.sha256(json.dumps(records, ensure_ascii=False,
                                    sort_keys=True).encode("utf-8")).hexdigest()


def load_positive_frame(path, tool="openspec"):
    frame = pd.read_csv(path, dtype=str, keep_default_na=False)
    required = set(KEY + ["requirement_text", "matched_categories", "spec_tool"])
    if not required.issubset(frame):
        raise ValueError(f"Missing columns: {sorted(required - set(frame))}")
    if tool != "all":
        frame = frame[frame.spec_tool.str.lower() == tool.lower()].copy()
    if frame.empty:
        raise ValueError("No positive lines in the requested scope.")
    # Canonical category sets create mutually exclusive sampling strata.
    def canonical(value):
        cats = set(value.split(";"))
        if not cats or not cats <= set(CATEGORIES):
            raise ValueError(f"Unknown or empty category set: {value}")
        return ";".join(sorted(cats))
    frame["matched_categories"] = frame.matched_categories.map(canonical)
    for _, group in frame.groupby(KEY, sort=False):
        if len(group[["requirement_text", "matched_categories", "spec_tool"]]
               .drop_duplicates()) != 1:
            raise ValueError("Conflicting duplicate spec/line records.")
    frame = frame.drop_duplicates(KEY).sort_values(KEY).reset_index(drop=True)
    frame["stratum"] = frame.spec_tool + "|" + frame.matched_categories
    return frame


def allocate(counts, target, category_coverage=False):
    """Allocate disjoint strata, retaining rare strata and category coverage."""
    counts = {str(k): int(v) for k, v in sorted(counts.items()) if v > 0}
    if target <= 0 or not counts:
        raise ValueError("A positive target and nonempty population are required.")
    quotas = {k: min(2, n) for k, n in counts.items()}
    if category_coverage:
        for cat in CATEGORIES:
            relevant = [k for k in counts if cat in k.split("|", 1)[1].split(";")]
            goal = min(3, sum(counts[k] for k in relevant))
            while sum(quotas[k] for k in relevant) < goal:
                available = [k for k in relevant if quotas[k] < counts[k]]
                chosen = max(available, key=lambda k: (counts[k] - quotas[k], k))
                quotas[chosen] += 1
    # The requested size is a target: mandatory coverage may require more rows.
    size = min(sum(counts.values()), max(target, sum(quotas.values())))
    while sum(quotas.values()) < size:
        candidates = [k for k in counts if quotas[k] < counts[k]]
        chosen = max(candidates, key=lambda k: (counts[k] / (quotas[k] + 1), k))
        quotas[chosen] += 1
    return quotas


def check_output(path):
    """Never silently replace a sample, labeled or otherwise."""
    path = Path(path)
    if path.exists() or path.with_suffix(".json").exists():
        raise FileExistsError(f"Refusing to overwrite sample/manifest: {path}")


def write_sample(frame, counts, path, metadata):
    path = Path(path)
    check_output(path)
    frame = frame.copy()
    if frame.empty or frame.duplicated(KEY).any():
        raise ValueError("Sample must be nonempty and unique by spec/line.")
    sample_counts = frame.stratum.value_counts().to_dict()
    if set(counts) != set(sample_counts):
        raise ValueError("Every population stratum must be represented.")
    frame["population_n"] = frame.stratum.map(counts).astype(int)
    frame["sample_n"] = frame.stratum.map(sample_counts).astype(int)
    frame["sampling_weight"] = frame.population_n / frame.sample_n
    for column in HUMAN_COLUMNS:
        frame[column] = ""
    # Hash the actual CSV serialization, not in-memory float representations.
    serialized = frame.to_csv(index=False, lineterminator="\n")
    from io import StringIO
    frozen = pd.read_csv(StringIO(serialized), dtype=str, keep_default_na=False)
    metadata = dict(metadata, seed=SEED, population_n=sum(counts.values()),
                    sample_n=len(frame), strata=counts, payload_sha256=payload_sha(frozen),
                    human_columns=list(HUMAN_COLUMNS), schema_version=1)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(serialized, encoding="utf-8")
    path.with_suffix(".json").write_text(json.dumps(metadata, indent=2,
                                                    ensure_ascii=False) + "\n",
                                       encoding="utf-8")
    print(f"Written {len(frame)} / {sum(counts.values())} eligible lines: {path}")


def wilson(successes, n, alpha=0.05):
    """Wilson score limits, including zero/all successes; undefined for n=0."""
    if n == 0:
        return (float("nan"), float("nan"))
    if not 0 <= successes <= n or not 0 < alpha < 1:
        raise ValueError("Invalid Wilson inputs.")
    z = NormalDist().inv_cdf(1 - alpha / 2)
    p = successes / n
    denominator = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denominator
    radius = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominator
    return max(0., centre - radius), min(1., centre + radius)


def read_labeled(path):
    path = Path(path)
    frame = pd.read_csv(path, dtype=str, keep_default_na=False)
    metadata = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
    if payload_sha(frame) != metadata["payload_sha256"]:
        raise ValueError(f"Machine fields changed in {path}")
    if frame.empty or frame.duplicated(KEY).any():
        raise ValueError("Empty or duplicated sample.")
    labels = frame.label.str.strip()
    if not labels.isin(["0", "1"]).all():
        raise ValueError(f"PENDING/INVALID human labels in {path}: "
                         f"{int((~labels.isin(['0', '1'])).sum())} / {len(frame)}")
    frame["label"] = labels.astype(int)
    if "human_categories" not in frame:
        raise ValueError("human_categories is required for category recall.")
    for _, row in frame.iterrows():
        cats = set(row.human_categories.strip().split(";")) - {""}
        if not cats <= set(CATEGORIES) or (row.label == 1 and not cats):
            raise ValueError("Positive labels require valid human_categories.")
        if row.label == 0 and cats:
            raise ValueError("Negative labels must have empty human_categories.")
    second = frame.label_2.str.strip()
    if second.ne("").any() and not second.isin(["0", "1"]).all():
        raise ValueError("Second-coder labels must be complete and binary.")
    return frame, metadata


def estimated_total(frame, outcome, alpha):
    """Estimate population successes and propagate stratum score limits."""
    estimate = low = high = 0.
    for _, group in frame.assign(_outcome=outcome).groupby("stratum"):
        population = int(group.population_n.iloc[0])
        n = len(group)
        k = int(group._outcome.sum())
        lo, hi = wilson(k, n, alpha)
        if n == population:
            lo = hi = k / n
        estimate += population * k / n
        low += population * lo
        high += population * hi
    return estimate, low, high


def cohen_kappa(first, second):
    first, second = np.asarray(first), np.asarray(second)
    if len(first) == 0 or len(first) != len(second):
        raise ValueError("Two equal nonempty label arrays are required.")
    observed = np.mean(first == second)
    expected = sum(np.mean(first == v) * np.mean(second == v) for v in (0, 1))
    return observed, ((observed - expected) / (1 - expected)
                      if expected < 1 else float("nan"))


def analyze(positive, negative):
    pos, pm = read_labeled(positive)
    neg, nm = read_labeled(negative)
    for field in ("scope", "positive_source_sha256", "extractor_sha256"):
        if pm[field] != nm[field]:
            raise ValueError(f"Incompatible sampling frames: {field}")
    if nm["positive_population_n"] != pm["population_n"]:
        raise ValueError("Positive population sizes disagree.")
    print("=== M9 - Human validation (spec lines, NOT task-level validation) ===")
    print(f"Scope: {pm['scope']}; recall CONDITIONAL on >=1 detected line/spec")
    strata = pos.stratum.nunique() + neg.stratum.nunique()
    alpha = .05 / strata
    tp, tp_lo, tp_hi = estimated_total(pos, pos.label, alpha)
    fn, fn_lo, fn_hi = estimated_total(neg, neg.label, alpha)
    npos = pm["population_n"]
    precision = tp / npos
    print(f"Weighted precision: {tp:.2f} estimated TP / {npos} detected lines = "
          f"{precision:.2%}; propagated bounds [{tp_lo/npos:.2%}, {tp_hi/npos:.2%}]")
    print("DECISION:", decision(precision))
    for name, frame in (("detected", pos), ("not detected", neg)):
        print(f"\nWithin-stratum Wilson 95% ({name}):")
        for stratum, group in frame.groupby("stratum"):
            k, n = int(group.label.sum()), len(group)
            lo, hi = wilson(k, n)
            print(f"  {stratum}: {k}/{n} = {k/n:.2%} [{lo:.2%}, {hi:.2%}]")
    def report_recall(name, detected, missed):
        t, tl, th = detected
        f, fl, fh = missed
        value = t / (t + f) if t + f else float("nan")
        low = tl / (tl + fh) if tl + fh else 0.
        high = th / (th + fl) if th + fl else 1.
        print(f"{name}: estimated TP={t:.2f}, FN={f:.2f}; recall={value:.2%} "
              f"[{low:.2%}, {high:.2%}]")
    print("\nApproximate propagated simultaneous 95% bounds (Bonferroni Wilson).")
    print("No finite-population correction or spec/repository cluster adjustment.")
    report_recall("Overall conditional", (tp, tp_lo, tp_hi), (fn, fn_lo, fn_hi))
    for cat in CATEGORIES:
        mask = pos.matched_categories.str.split(";").map(lambda x: cat in x)
        subset = pos[mask]
        if len(subset):
            # Detection-category precision: domain membership comes from regex.
            t, tl, th = estimated_total(subset, subset.label, .05 / subset.stratum.nunique())
            denominator = sum(int(g.population_n.iloc[0])
                              for _, g in subset.groupby("stratum"))
            k, n = int(subset.label.sum()), len(subset)
            wl, wh = wilson(k, n)
            print(f"\n{cat} precision: weighted {t/denominator:.2%} "
                  f"[{tl/denominator:.2%}, {th/denominator:.2%}]; "
                  f"sample-only Wilson {k}/{n} [{wl:.2%}, {wh:.2%}] "
                  "(unweighted, not the population estimate)")
        # Recall categories are HUMAN domains, including previously unseen terms.
        pcat = pos.human_categories.str.split(";").map(lambda x: cat in x) & pos.label.eq(1)
        ncat = neg.human_categories.str.split(";").map(lambda x: cat in x) & neg.label.eq(1)
        report_recall(cat + " conditional",
                      estimated_total(pos, pcat, alpha), estimated_total(neg, ncat, alpha))
    for name, frame in (("precision", pos), ("recall", neg)):
        second = frame.label_2.str.strip()
        if second.ne("").any():
            if not second.isin(["0", "1"]).all():
                raise ValueError("Second-coder labels must be complete and binary.")
            agreement, kappa = cohen_kappa(frame.label, second.astype(int))
            print(f"{name}: unweighted agreement={agreement:.2%}; kappa={kappa:.3f}; "
                  f"n={len(frame)}; reliability threshold >=0.7: {kappa >= .7}")
    print("\nNo global recall or claim of conservative bias in the never bridge.")
    print("Approval here does not authorize task-level M9 outcome analysis.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--positive", type=Path, default=DATA / "m9_vocab_sample.csv")
    parser.add_argument("--negative", type=Path, default=DATA / "m9_recall_sample.csv")
    args = parser.parse_args()
    try:
        analyze(args.positive, args.negative)
    except (ValueError, OSError, KeyError) as error:
        parser.exit(2, f"Analysis blocked: {error}\n")


if __name__ == "__main__":
    main()