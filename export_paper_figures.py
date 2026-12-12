"""Export column-sized paper figures without modifying dashboard images.

Run ``python export_paper_figures.py``. Outputs live in ``data/paper``.
See ``docs/paper_figures.md`` for captions and accessibility limitations.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import chart_style as cs
import duckdb
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chart_by_bucket import BUCKETS, MIN_LABEL_SHARE
from chart_paper_gap import REF, summarize

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "data" / "classification_checked_20261211" / "classification_results.csv"
OUTPUT = HERE / "data" / "paper"
COLUMN_WIDTH = 3.5  # inches; verify against the manuscript's final column width
IDEAL_HEIGHT_RATIO = 1 / 2
STRATA_HEIGHT_RATIO = 1.25 / 2
HEIGHT_SCALE = 0.84  # reduce all prior image heights by 16%, without scaling fonts
MAX_HEIGHT_RATIO = 1.5 / 2  # exception for readability, not the default layout
DPI = 600
FONT_SIZE = 8
HATCHES = {
    "never": "///",
    "deleted_before_anchor": "...",
    "created_later": "xxx",
    "renamed": "ooo",
    "alternative_path": "+++",
    "other": "***",
}
LABELS = dict(cs.CLASS_LABEL)
LABELS["never"] = "no addition detected"


def apply_paper_style():
    """Keep the existing palette, with readable text at native column size."""
    cs.apply_style()
    plt.rcParams.update({
        "font.size": FONT_SIZE,
        "axes.labelsize": FONT_SIZE,
        "xtick.labelsize": FONT_SIZE,
        "ytick.labelsize": FONT_SIZE,
        "legend.fontsize": FONT_SIZE,
        "pdf.fonttype": 42,
        "hatch.linewidth": 0.45,
        "savefig.bbox": None,
    })


def history_tables(frame):
    """Reference counts, without weighting or deduplication."""
    required = {"classification", "star_bucket", "repo_name"}
    if not required.issubset(frame.columns) or frame.empty:
        raise ValueError("History results must contain nonempty reference-level data")
    unknown = set(frame.classification.dropna()) - set(HATCHES)
    if unknown or frame[list(required)].isna().any().any():
        raise ValueError(f"Missing metadata or unknown categories: {unknown}")
    if set(frame.star_bucket) - set(BUCKETS):
        raise ValueError("Unknown popularity stratum")
    observed = [key for key, *_ in cs.CLASSES if key in set(frame.classification)]
    counts = frame.classification.value_counts().reindex(observed)
    global_table = counts.rename_axis("classification").to_frame("references")
    global_table["share_pct"] = counts / counts.sum() * 100
    cross = pd.crosstab(frame.star_bucket, frame.classification).reindex(
        index=BUCKETS, columns=observed, fill_value=0)
    if (cross.sum(axis=1) == 0).any():
        raise ValueError("Each plotted popularity stratum must contain references")
    return global_table, cross


def gap_figure(table):
    selected = table.loc[["total", "change_proposal", "archived"]]
    fig, ax = plt.subplots(figsize=(COLUMN_WIDTH, COLUMN_WIDTH * IDEAL_HEIGHT_RATIO * HEIGHT_SCALE))
    fig.subplots_adjust(left=0.25, right=0.98, bottom=0.34, top=0.97)
    bars = ax.barh(["Total", "Active", "Archived"], selected.rate,
                   color=[cs.BLUE, cs.NAVY, cs.BROWN], edgecolor=cs.INK,
                   linewidth=0.8, height=0.52)
    for bar, row in zip(bars, selected.itertuples()):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                f"{row.rate:.1f}%\n({row.absent:,}/{row.total:,})",
                va="center", fontsize=FONT_SIZE)
    ax.invert_yaxis()
    ax.set_xlim(0, max(35, selected.rate.max() * 2.1))
    ax.set_xticks([0, 10, 20, 30])
    ax.set_xlabel("References absent at anchor (%)")
    cs.pct_axis(ax, "x")
    cs.hgrid(ax)
    return fig


def outcomes_figure(table):
    fig, ax = plt.subplots(figsize=(COLUMN_WIDTH, COLUMN_WIDTH * IDEAL_HEIGHT_RATIO * HEIGHT_SCALE))
    fig.subplots_adjust(left=0.39, right=0.98, bottom=0.32, top=0.97)
    keys = list(table.index)
    bars = ax.barh([LABELS[key] for key in keys], table.share_pct,
                   color=[cs.CLASS_COLOR[key] for key in keys], edgecolor=cs.INK,
                   linewidth=0.8, height=0.6)
    for bar, key, row in zip(bars, keys, table.itertuples()):
        bar.set_hatch(HATCHES[key])
        ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2,
                f"{row.share_pct:.1f}% ({row.references:,})",
                va="center", fontsize=FONT_SIZE)
    ax.invert_yaxis()
    ax.set_xlim(0, max(90, table.share_pct.max() * 1.65))
    ax.set_xticks([0, 20, 40, 60, 80])
    cs.pct_axis(ax, "x")
    cs.hgrid(ax)
    ax.set_xlabel("References (%)")
    return fig


def bucket_figure(cross):
    totals = cross.sum(axis=1)
    shares = cross.div(totals, axis=0) * 100
    fig, ax = plt.subplots(figsize=(COLUMN_WIDTH, COLUMN_WIDTH * STRATA_HEIGHT_RATIO * HEIGHT_SCALE))
    fig.subplots_adjust(left=0.18, right=0.98, bottom=0.49, top=0.96)
    x = np.arange(len(BUCKETS))
    bottom = np.zeros(len(BUCKETS))
    for key in cross.columns:
        values = shares[key].to_numpy()
        ax.bar(x, values, 0.56, bottom=bottom, color=cs.CLASS_COLOR[key],
               edgecolor=cs.INK, linewidth=0.8, hatch=HATCHES[key])
        for xi, value, base in zip(x, values, bottom):
            if value >= MIN_LABEL_SHARE:
                ax.text(xi, base + value / 2, f"{value:.0f}%", ha="center",
                        va="center", fontsize=FONT_SIZE, color=cs.INK,
                        bbox=dict(facecolor="white", edgecolor="none", pad=0.8))
        bottom += values
    for xi, total in zip(x, totals):
        ax.text(xi, 102, f"n = {int(total):,}", ha="center", va="bottom")
    ax.set_ylim(0, 112)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    cs.pct_axis(ax)
    ax.set_xticks(x, [f"{bucket} stars" for bucket in BUCKETS])
    ax.set_ylabel("References (%)")
    ax.grid(False, axis="x")
    legend_labels = dict(LABELS)
    legend_labels["never"] = "no addition\ndetected"
    legend_labels["deleted_before_anchor"] = "deleted before\nanchor"
    legend_labels["alternative_path"] = "alternative\npath"
    cs.legend(ax, [(legend_labels[key], cs.CLASS_COLOR[key], HATCHES[key])
                   for key in cross.columns], loc="lower center",
              bbox_to_anchor=(0.5, 0.015), bbox_transform=fig.transFigure,
              ncol=3, handlelength=1.1,
              columnspacing=0.7, handletextpad=0.4,
              borderaxespad=0, labelspacing=0.25)
    return fig


def validate_figure(fig):
    """Check rendered text bounds and minimum native font size, not PDF tagging."""
    if fig.get_figheight() / fig.get_figwidth() > MAX_HEIGHT_RATIO + 1e-9:
        raise ValueError("Figure exceeds the maximum width:height proportion of 2:1.5")
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    canvas = fig.bbox
    texts = [text for text in fig.findobj(plt.Text)
             if text.get_visible() and text.get_text().strip()]
    for text in texts:
        if text.get_fontsize() < FONT_SIZE:
            raise ValueError(f"Small text: {text.get_text()}")
        bounds = text.get_window_extent(renderer)
        if (bounds.x0 < canvas.x0 - 1 or bounds.y0 < canvas.y0 - 1
                or bounds.x1 > canvas.x1 + 1 or bounds.y1 > canvas.y1 + 1):
            raise ValueError(f"Text outside figure: {text.get_text()}")
    return len(texts)


def export(fig, stem, description, output):
    validate_figure(fig)
    output.mkdir(parents=True, exist_ok=True)
    try:
        fig.savefig(output / f"{stem}.pdf", bbox_inches=None,
                    metadata={"Title": stem, "Subject": description,
                              "Creator": "export_paper_figures.py"})
        fig.savefig(output / f"{stem}.png", dpi=DPI, bbox_inches=None,
                    metadata={"Description": description,
                              "Software": "export_paper_figures.py"})
    finally:
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=OUTPUT)
    parser.add_argument("--results", type=Path, default=RESULTS,
                        help="Successful reference assignments; error statuses must be separate")
    args = parser.parse_args()
    with duckdb.connect() as conn:
        rows = conn.execute(
            "SELECT artifact_path, exists_at_anchor FROM read_parquet(?) "
            "WHERE task_done=1 AND anchor_sha IS NOT NULL", [str(REF)]).fetchall()
        without = conn.execute(
            "SELECT count(*) FROM read_parquet(?) "
            "WHERE task_done=1 AND anchor_sha IS NULL", [str(REF)]).fetchone()[0]
        repositories = conn.execute(
            "SELECT repo_name, count(*) AS eligible, "
            "count(*) FILTER (WHERE exists_at_anchor=0) AS absent "
            "FROM read_parquet(?) WHERE task_done=1 AND anchor_sha IS NOT NULL "
            "GROUP BY repo_name ORDER BY absent DESC, repo_name", [str(REF)]).df()
        task_lists = conn.execute(
            "SELECT count(DISTINCT (repo_name,artifact_path)) FROM read_parquet(?) "
            "WHERE task_done=1 AND anchor_sha IS NOT NULL", [str(REF)]).fetchone()[0]
    repositories["absence_rate_pct"] = 100 * repositories.absent / repositories.eligible
    census = summarize(rows)
    frame = pd.read_csv(args.results)
    outcomes, cross = history_tables(frame)
    repos = frame.repo_name.nunique()
    history_note = (
        f"Unweighted procedure assignments among {len(frame):,} missing relative paths "
        f"with directories and extensions from {repos} repositories. "
        "Assignments were not independently validated. No addition detected concerns "
        "recovered history, not proof of non-implementation. "
        "Rename records do not establish presence at the anchor; temporal rules "
        "compare committer timestamps, not ancestry. "
    )
    descriptions = {
        "chart_paper_gap": "Horizontal bars show references recorded absent at the anchor. "
            + " ".join(f"{name}: {int(census.loc[key, 'absent']):,} of "
                       f"{int(census.loc[key, 'total']):,} "
                       f"({census.loc[key, 'rate']:.1f}%)."
                       for key, name in [("total", "Total"),
                                         ("change_proposal", "Active"),
                                         ("archived", "Archived")])
            + f" Denominators retain {int(census.loc['total', 'ambiguous']):,} ambiguous statuses; "
              f"{without:,} completed references without anchors are excluded. "
              "Total includes residual lifecycle groups. Counts are references, not tasks.",
        "chart_outcomes": "Horizontal bars. " + history_note + " ".join(
            f"{LABELS[key]}: {int(row.references):,} ({row.share_pct:.1f}%)."
            for key, row in outcomes.iterrows()),
        "chart_by_bucket": "Stacked bars by recorded repository stars. " + history_note
            + " ".join(
                f"{bucket} stars, {int(cross.loc[bucket].sum()):,} references: "
                + "; ".join(f"{LABELS[key]} {int(cross.loc[bucket, key]):,} "
                            f"({100 * cross.loc[bucket, key] / cross.loc[bucket].sum():.1f}%)"
                            for key in cross.columns) + "." for bucket in BUCKETS),
    }
    captions = {
        "chart_paper_gap": "Active changes had nearly twice the recorded absence rate of archived "
            f"changes ({census.loc['change_proposal', 'rate']:.1f}% vs. {census.loc['archived', 'rate']:.1f}%). "
            "Labels show absent/eligible reference counts; "
            "denominators retain ambiguous statuses.",
        "chart_outcomes": f"No addition detected accounted for {outcomes.loc['never', 'share_pct']:.1f}% "
            f"of {len(frame):,} procedure assignments from {repos} repositories. "
            "Percentages are unweighted; assignments were not independently validated.",
        "chart_by_bucket": "The most frequent assignments by increasing popularity stratum were "
            + ", ".join(LABELS[cross.loc[bucket].idxmax()] for bucket in BUCKETS) + ". "
            "Percentages are unweighted within-stratum reference shares; counts above bars indicate "
            f"references. Segments of at least {MIN_LABEL_SHARE:g}% are labeled.",
    }
    if list(cross.idxmax(axis=1)) == ["deleted_before_anchor", "never", "never"]:
        captions["chart_by_bucket"] = (
            "No addition detected was the most frequent assignment in the two higher-popularity "
            "strata, but not in the 0–9-star stratum. Percentages are unweighted within-stratum "
            "reference shares; counts above bars indicate references. "
            f"Segments of at least {MIN_LABEL_SHARE:g}% are labeled.")
    with plt.rc_context():
        apply_paper_style()
        for stem, fig in [("chart_paper_gap", gap_figure(census)),
                          ("chart_outcomes", outcomes_figure(outcomes)),
                          ("chart_by_bucket", bucket_figure(cross))]:
            export(fig, stem, descriptions[stem], args.output_dir)
    census.to_csv(args.output_dir / "chart_paper_gap.csv")
    repositories.to_csv(args.output_dir / "rq1_repository_summary.csv", index=False)
    outcomes.to_csv(args.output_dir / "chart_outcomes.csv")
    cross.to_csv(args.output_dir / "chart_by_bucket.csv")
    manifest = {"width_inches": COLUMN_WIDTH, "png_dpi": DPI,
                "rq1_repository_context": {"repositories": len(repositories), "task_list_paths": task_lists,
                    "median_repository_absence_pct": float(repositories.absence_rate_pct.median()),
                    "top_ten_by_absent_count": int(repositories.head(10).absent.sum()),
                    "top_ten_absent_share_pct": float(100 * repositories.head(10).absent.sum() / repositories.absent.sum())},
                "classification_source": args.results.resolve().relative_to(HERE).as_posix()
                    if args.results.resolve().is_relative_to(HERE) else args.results.name,
                "ideal_height_to_width": IDEAL_HEIGHT_RATIO,
                "maximum_height_to_width": MAX_HEIGHT_RATIO,
                "height_scale_from_previous_layout": HEIGHT_SCALE,
                "minimum_font_pt": FONT_SIZE,
                "pdf_accessibility": "Not tagged; metadata does not replace document alternative text.",
                "figures": {key: {"caption": captions[key], "description": value}
                            for key, value in descriptions.items()}}
    (args.output_dir / "figures.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Exported three PDF/PNG pairs, CSV tables and descriptions to {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()