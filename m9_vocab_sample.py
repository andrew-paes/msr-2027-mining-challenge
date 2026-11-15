# %% [0] M9 - Precision sample of vocabulary-matched spec lines
#   Data:        data/accessibility_requirements.csv (no verifiable filter)
#   Criterion:   Unique spec/line, disjoint tool/category-set strata, seed 42
#   Output:      Human labels remain EMPTY; no accuracy results are computed
# =====================================================================
"""Draw a reproducible precision sample; preserve all existing sample files."""
import argparse
from pathlib import Path

import pandas as pd

from m9_analysis import (DATA, HERE, SEED, allocate, check_output, file_sha,
                         load_positive_frame, write_sample)


def draw(frame, size=100):
    counts = frame.stratum.value_counts().sort_index().to_dict()
    quotas = allocate(counts, size, category_coverage=True)
    selected = [group.sample(n=quotas[stratum], random_state=SEED)
                for stratum, group in frame.groupby("stratum", sort=True)]
    return pd.concat(selected).sort_values(["stratum", "file_url_sha16", "line_number"]), counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DATA / "accessibility_requirements.csv")
    parser.add_argument("--output", type=Path, default=DATA / "m9_vocab_sample.csv")
    parser.add_argument("--tool", default="openspec", help="Default: openspec; use all for supplementary calibration")
    parser.add_argument("--size", type=int, default=100)
    args = parser.parse_args()
    check_output(args.output)
    frame = load_positive_frame(args.source, args.tool)
    sample, counts = draw(frame, args.size)
    write_sample(sample, counts, args.output, {
        "kind": "precision", "scope": args.tool.lower(), "requested_n": args.size,
        "positive_source": str(args.source.resolve()),
        "positive_source_sha256": file_sha(args.source),
        "extractor_sha256": file_sha(HERE / "extract_accessibility.py"),
        "sampling": "SRS without replacement within tool/category-set strata; >=3/category if available",
    })
    for category in sorted(set(";".join(frame.matched_categories).split(";"))):
        n = sample.matched_categories.str.split(";").map(lambda x: category in x).sum()
        total = frame.matched_categories.str.split(";").map(lambda x: category in x).sum()
        print(f"  {category}: {n} sampled / {total} detected lines (overlapping categories)")


if __name__ == "__main__":
    main()