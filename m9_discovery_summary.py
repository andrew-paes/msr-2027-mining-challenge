"""Summarize the reference census and preliminary history categories.

Accessibility is exploratory; task-level association remains blocked.
"""
from pathlib import Path

from chart_utils import chart_sources, chart_status

HERE = Path(__file__).resolve().parent

# (png, meaning, script) — the input files each chart depends on live in
# chart_utils.CHART_SOURCES, so there is one list of dependencies, not two.
CHARTS = [
    ("chart_m0_sample.png", "M0 - strongly right-skewed n_lines", "chart_m0.py"),
    ("chart_m0_tools.png", "M0 - one tool dominates the sample", "chart_m0_tools.py"),
    ("chart_m1_sample_full.png", "M1 - sample 6.1% of specs, 89% of PRs", "chart_m1.py"),
    ("chart_m1_tools.png", "M1 - one tool dominates the full corpus", "chart_m1_tools.py"),
    ("chart_m2_pivot.png", "M2 - all PRs merged -> traceability", "chart_m2.py"),
    ("chart_paper_gap.png", "Paper - reference census by lifecycle", "chart_paper_gap.py"),
    ("chart_census.png", "M3 - 10.3% of 332,168 with-anchor (8,746 without); 17.7% vs 9.0%; 73.5% in archived", "chart_census.py"),
    ("chart_m4_discovery.png", "M4 - exists_at_anchor not binary", "chart_m4.py"),
    ("chart_taxonomy.png", "M5 - 91% relative/bare forms with extensions", "chart_taxonomy.py"),
    ("chart_accessibility.png", "M6 - 27.1% carry lexical indicator", "chart_accessibility.py"),
    ("chart_m7_calibration.png", "M7 - 15.2% path-string differences, not proven renames", "chart_m7.py"),
    ("chart_outcomes.png", "M8 - 84% assigned never/deleted (unweighted)", "chart_outcomes.py"),
    ("chart_by_bucket.png", "M8 - preliminary procedure categories by popularity (unweighted sample)", "chart_by_bucket.py"),
    ("chart_bridge.png", "M8 - exploratory detection and assigned never", "chart_bridge.py"),
    ("chart_bridge_repo.png", "M8 - repo-level never rate (Mann-Whitney, p in the figure)", "chart_bridge_repo.py"),
]

print("=== M9 — the arc of the discovery ===")
print("1. The data is strongly right-skewed (M0).")
print("2. The sample is a star-curated 6% slice; migrate to full (M1).")
print("3. The traceability question is the one the data supports (M2).")
print("4. 10.3% of completed-task references are absent at the anchor; the gap concentrates")
print("   in active change proposals: 17.7% vs 9.0% archived (M3).")
print("5. 91% have relative/bare forms with extensions; syntax only (M5).")
print("6. 27.1% of detected candidate lines carry a lexical indicator (M6).")
print("7. 15.2% of resolved paths normalize elsewhere (M7).")
print("8. 84% is the sum of assigned never/deleted categories in the observed sample;")
print("   composition varies by popularity, not demonstrated maturity or implementation.")
print("   Accessibility is exploratory; clone failures limit coverage (M8).")

print(f"\n=== the {len(CHARTS)} result charts ===")
for fname, meaning, script in CHARTS:
    p = HERE / "data" / fname
    exists, stale = chart_status(p, *chart_sources(fname))
    if not exists:
        status = f"MISSING - run 'python {script}'"
    elif stale:
        status = "STALE - run 'make charts'"
    else:
        status = "ok"
    print(f"  {fname:<28} {meaning:<46} [{status}]")

print("\nRegenerate all charts (and the CSVs that feed them) with:  make charts")
print("\nRead order: m0 -> m1 -> ... -> m8 -> m9 (this file).")
