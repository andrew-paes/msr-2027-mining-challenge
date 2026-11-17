"""Streamlit dashboard: the SpecMine discovery walkthrough (M0-M8 + Discovery).

Run with:  py -m streamlit run app.py

Every figure is shown with its accessible description as the caption (Streamlit
uses ``caption`` as the image's alt text) and with the table it was drawn from,
so the numbers are reachable without seeing the picture.
"""
from pathlib import Path

import streamlit as st

import chart_style as cs
import chart_tables
from chart_utils import chart_sources, chart_status

st.set_page_config(page_title="MSR 2027 - Discovery walkthrough", layout="wide")
st.title("SpecMine discovery walkthrough")
st.caption("The line of reasoning from the data to the central result (SpecMine-only).")

DATA_DIR = Path(__file__).resolve().parent / "data"


def phase(title):
    st.markdown(
        f'<h3 style="color:#0b5394; margin-top:1.5rem; margin-bottom:0.5rem;">{title}</h3>',
        unsafe_allow_html=True,
    )


def caption(text):
    st.markdown(
        f'<div style="font-size:1.5rem; line-height:1.5; color:#666;">{text}</div>',
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def table_for(fname):
    """The data behind a chart (cached: some loaders read the parquet layer)."""
    return chart_tables.table_for(fname)


def show_png(fname, with_data=True):
    path = DATA_DIR / fname
    if not path.exists():
        st.info(f"{fname} not found - run `make charts`.")
        return
    st.image(str(path), caption=cs.alt_text(fname), width="stretch")
    _exists, stale = chart_status(path, *chart_sources(fname))
    if stale:
        st.warning(f"`{fname}` is older than its data - run `make charts`.")
    if not with_data:
        return
    table = table_for(fname)
    if table is not None:
        with st.expander("Dados deste gráfico"):
            st.dataframe(table, width="stretch", hide_index=True)


t0, t1, t2, t3, t4, t5, t6, t7, t8, td = st.tabs(
    ["M0", "M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "Discovery"]
)

with t0:
    phase("M0 - Sample stats: is the data strongly right-skewed?")
    caption(
        "The SpecMine sample is strongly right-skewed: n_lines has mean 91, median 56 and skew 11.4 "
        "(Shapiro-Wilk p ~ 0). This justifies non-parametric "
        "tests throughout the analysis. The sample is 77.4% OpenSpec, the only of the 17 tools with "
        "the task-done + anchor-commit marking that makes traceability answerable."
    )
    show_png("chart_m0_sample.png")
    show_png("chart_m0_tools.png")

with t1:
    phase("M1 - Sample vs Full: is the sample representative?")
    caption(
        "The sample is a small star-curated slice: 28,583 specs = 6.1% of the full 470,795 and "
        "7.0% of the code references; the PR layer is 5,335 (89% of 5,992). The full dataset is "
        "needed for the census. OpenSpec dominates the full (58.4%), and the sample over-represents it (77.4%)."
    )
    show_png("chart_m1_sample_full.png")
    show_png("chart_m1_tools.png")

with t2:
    phase("M2 - The pivot: which question does the data support?")
    caption(
        "Every spec-touching PR in the dataset is merged (is_merged=1 for all 5,992), so "
        "'rejected by a human reviewer' is not observable - the review question (Q3) is dropped. "
        "The traceability question (does a checked-off task actually ship as code?) is the one "
        "the data supports."
    )
    show_png("chart_m2_pivot.png")

with t3:
    phase("M3 - Census: does the gap exist at scale?")
    caption(
        "34,227 references (10.3% of the 332,168 done references with a resolvable anchor) are "
        "marked done but have no code at the anchor commit - a population-level phenomenon. The missing rate is higher in active changes (17.7% vs 9.0% archived changes), but in absolute terms most missing references occur in archived changes (73.5% vs 26.5%), because that group is far larger."
    )
    show_png("chart_census.png")

with t4:
    phase("M4 - Discovery: exists_at_anchor is not binary")
    caption(
        "exists_at_anchor is 0 (51,979), 1 (361,083), 2 (130, in 5 repos) and NULL (22,209); "
        "NULL happens exactly when anchor_sha is NULL. The column is under-documented - a "
        "data-quality contribution."
    )
    show_png("chart_m4_discovery.png")

with t5:
    phase("M5 - Taxonomy: path syntax")
    caption(
        "Approximately 91% have relative or bare forms with extensions (17,799 + 13,326); other forms "
        "are not necessarily noise. Shape does not validate existence or resolver accuracy."
    )
    show_png("chart_taxonomy.png")

with t6:
    phase("M6 - Accessibility: what do the specs ask?")
    caption(
        "97,883 candidate lines across 10,717 repos; 27.1% carry a lexical indicator. Selected tools "
        "(openspec 37.0%, speckit 35.6%) carry that indicator more "
        "often than docs_embedded (8.9%); candidates are not human-confirmed requirements."
    )
    show_png("chart_accessibility.png")

with t7:
    phase("M7 - Calibration: how much is path normalization?")
    caption(
        "Among the references with a clean relative path that DO resolve, 15.2% resolve at a "
        "different path than written - the rename/normalization burden the next layer must "
        "recover. (The rate for bare filenames measures the resolver, not the repository.)"
    )
    show_png("chart_m7_calibration.png")

with t8:
    phase("M8 - preliminary history categories and exploratory accessibility")
    caption(
        "The procedure assigns 84% of observed references to never or deleted-before-anchor. "
        "Category composition varies by repository popularity; these unweighted sample "
        "proportions do not prove implementation status. Never means no addition detected in "
        "recovered history. Clone failures limit coverage, including the 100+ star band. "
        "Accessibility remains exploratory, with exposure requiring revision."
    )
    show_png("chart_outcomes.png")
    show_png("chart_by_bucket.png")
    show_png("chart_bridge.png")
    show_png("chart_bridge_repo.png")

with td:
    phase("M9 - Discovery: the full arc (M0 -> M8)")
    caption(
        "Reference census: 10.3% absent, with 17.7% active versus 9.0% archived. "
        "Path syntax does not validate existence. History categories are preliminary "
        "and vary by popularity; accessibility remains exploratory, not task-level evidence."
    )
    for label, fname, meaning in [
        ("M0", "chart_m0_sample.png", "strongly right-skewed: skew 11.4"),
        ("M0", "chart_m0_tools.png", "one tool dominates the sample"),
        ("M1", "chart_m1_sample_full.png", "sample = 6.1% of specs, 89% of PRs"),
        ("M1", "chart_m1_tools.png", "the same tool dominates the full corpus"),
        ("M2", "chart_m2_pivot.png", "all 5,992 PRs merged -> scope to traceability"),
        ("M3", "chart_census.png", "34,227 = 10.3% done-but-missing; 17.7% change_proposal vs 9.0% archived"),
        ("Paper", "chart_paper_gap.png", "reference-level census: total, active and archived denominators"),
        ("M4", "chart_m4_discovery.png", "exists_at_anchor is 0/1/2/NULL, not binary"),
        ("M5", "chart_taxonomy.png", "91% relative/bare path forms with extensions"),
        ("M6", "chart_accessibility.png", "27.1% verifiable"),
        ("M7", "chart_m7_calibration.png", "15.2% path-string differences, not proven renames"),
        ("M8", "chart_outcomes.png", "84% assigned never/deleted; preliminary unweighted sample"),
        ("M8", "chart_by_bucket.png", "preliminary procedure-assigned categories by popularity; unweighted observed sample"),
        ("M8", "chart_bridge.png", "exploratory detection vs never among absent references"),
        ("M8", "chart_bridge_repo.png", "repo-level never rate (Mann-Whitney, p reported in the figure)"),
    ]:
        st.markdown(f"**{label}** - {meaning}")
        show_png(fname, with_data=False)
