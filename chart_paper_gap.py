"""Generate the short-paper reference-level census figure and its audit table."""
from collections import defaultdict
from pathlib import Path

import duckdb
import matplotlib.pyplot as plt
import pandas as pd

import chart_style as cs
from db import SPECMINE_DATA
from taxonomy import classify_spec_role

HERE = Path(__file__).resolve().parent
REF = Path(SPECMINE_DATA) / "openspec_code_refs.parquet"
OUT = HERE / "data" / "chart_paper_gap.png"


def summarize(rows):
    """Keep ambiguous observations in the historical denominator, by role."""
    counts = defaultdict(lambda: [0, 0, 0])
    for artifact_path, state in rows:
        role = classify_spec_role(artifact_path)
        for key in ("total", role):
            counts[key][0] += 1
            counts[key][1] += int(state == 0)
            counts[key][2] += int(state == 2)
    records = []
    for role, (total, absent, ambiguous) in counts.items():
        records.append(dict(role=role, total=total, absent=absent,
                            ambiguous=ambiguous, rate=100 * absent / total))
    return pd.DataFrame(records).set_index("role")


def main():
    with duckdb.connect() as conn:
        rows = conn.execute(
            "SELECT artifact_path, exists_at_anchor FROM read_parquet(?) "
            "WHERE task_done=1 AND anchor_sha IS NOT NULL", [str(REF)]
        ).fetchall()
        without = conn.execute(
            "SELECT count(*) FROM read_parquet(?) "
            "WHERE task_done=1 AND anchor_sha IS NULL", [str(REF)]
        ).fetchone()[0]
    table = summarize(rows)
    table.to_csv(OUT.with_suffix(".csv"))
    selected = table.loc[["total", "change_proposal", "archived"]]
    residual = table.drop(index=selected.index)
    cs.apply_style()
    fig, ax = plt.subplots(figsize=(7.1, 3.8))
    bars = ax.barh(["Total", "Active change", "Archived change"], selected.rate,
                   color=[cs.BLUE, cs.NAVY, cs.BROWN], edgecolor=cs.INK,
                   linewidth=0.8, height=0.55)
    for bar, row in zip(bars, selected.itertuples()):
        ax.text(bar.get_width() + 0.35, bar.get_y() + bar.get_height() / 2,
                f"{row.rate:.1f}%  ({row.absent:,} / {row.total:,})",
                va="center", fontsize=10)
    ax.invert_yaxis()
    ax.set_xlim(0, selected.rate.max() * 1.8)
    ax.set_xlabel("References recorded absent at anchor (%)")
    cs.pct_axis(ax, "x", 0)
    cs.hgrid(ax)
    cs.title(ax, "Reference absence at the anchor",
             "OpenSpec references attached to completed tasks with a non-null anchor",
             width=80)
    cs.source_note(fig,
                   f"Denominators include {int(table.loc['total', 'ambiguous']):,} ambiguous states; "
                   f"total includes residual roles ({int(residual.absent.sum()):,}/"
                   f"{int(residual.total.sum()):,}). Excluded: {without:,} references without an anchor. "
                   "Reference counts, not distinct tasks.")
    fig.tight_layout()
    cs.save(fig, OUT)
    print(table.to_string())


if __name__ == "__main__":
    main()