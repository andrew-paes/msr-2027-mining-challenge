# MSR 2027 Mining Challenge — SpecMine discovery walkthrough

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**RQs congeladas — versão 1.0 (2026-11-15). Fonte: `docs/research_questions.json`.**

**RQ1 — principal, censo por referência**

Com que frequência as referências a código associadas a tarefas OpenSpec concluídas estão ausentes no commit-âncora, e como essa frequência varia entre mudanças ativas e arquivadas?

**RQ2 — secundária, descritiva/preliminar**

Como as referências ausentes da amostra M8, com caminhos relativos e extensão, são classificadas pelo procedimento de análise histórica, e como essa composição varia entre faixas de popularidade dos repositórios?

**Canonical English wording**

**RQ1:** How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2:** How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Acessibilidade/M9 não integra as RQs do short. Categorias históricas não comprovam falha de implementação; popularidade não é maturidade.
<!-- END FROZEN RESEARCH QUESTIONS -->

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![MSR 2027](https://img.shields.io/badge/MSR-2027-red.svg)](https://2027.msrconf.org/track/msr-2027-mining-challenge)

A reproduction-ready walkthrough of a discovery on the
[**SpecMine**](https://huggingface.co/datasets/ShyAgarwal/specmine) dataset
(spec-driven development), one of the two datasets offered in the **MSR 2027
Mining Challenge**. The other dataset, **GitSkills** (agent skills), was explored
and then scoped out: the traceability question that SpecMine supports was both
supported by the available fields, so this repository is SpecMine-only
(GitSkills appears below only as the scoped-out alternative).

**The central result.** Among 332,168 references attached to completed OpenSpec tasks with a non-null anchor, 34,227 (10.3%) were recorded as absent. The denominator includes 119 ambiguous states; 8,746 completed references without an anchor are excluded. Active and archived rates are 17.7% and 9.0%. These are reference counts, not distinct tasks or proof of implementation failure.

Approximately 91% of absent references have relative-path-with-extension or bare-filename-with-extension forms; syntax does not validate existence or resolution. The preliminary M8 procedure assigned 54.5% of 1,298 observed relative-path references to `never` and 29.5% to `deleted_before_anchor`. Their 84% sum is not proof of non-implementation. These unweighted results cover 137 of 152 sampled repositories; popularity is not maturity. Accessibility is a separate historical/future workstream, outside this short; its validation records do not establish task/repository exposure.

**Short-paper scope.** RQ1: reference absence by lifecycle (census). RQ2: procedure-assigned history categories (descriptive/preliminary). **No new human audit in this delivery.** The seven-case pilot is closed as instrument development, not classifier performance validation; decisions are recorded in `docs/m8_pilot_adjudicacao.md`. Use only `data/chart_paper_gap.png` and `data/chart_by_bucket.png`; supporting M8 coverage is in `docs/m8_sample_coverage.md`. See `docs/short_paper_results.md`. Accessibility/M9 results are outside this short; its separate decisions remain in `docs/m9_analysis_plan.md`. The M9 discovery gallery is a historical project walkthrough, not the paper's result selection.

## The discovery, step by step (M0–M9)

The analysis is a chain of ten milestones. Each is a short script that prints one
number (and, where relevant, one chart), so any result can be checked in
isolation:

| # | Script | Question | Result |
|---|---|---|---|
| M0 | `m0_sample_stats.py` | Is the sample strongly right-skewed? | `n_lines` skew 11.4 |
| M1 | `m1_sample_full.py` | Is the sample representative? | 28,583 specs = 6.1% of the full |
| M2 | `m2_pivot.py` | Which question does the data support? | all 5,992 PRs merged → traceability |
| M3 | `m3_census.py` | Does the gap exist at scale, and where? | 34,227 = 10.3%; 17.7% change_proposal vs 9.0% archived |
| M4 | `m4_discovery.py` | Is `exists_at_anchor` binary? | 0 / 1 / 2 / NULL — under-documented |
| M5 | `m5_taxonomy.py` | What path forms occur? | 91% relative/bare forms with extensions |
| M6 | `m6_accessibility.py` | Which candidates carry the lexical indicator? | 27.1% |
| M7 | `m7_calibration.py` | How much is path normalization? | 15.2% |
| M8 | `m8_bridge.py` | Which history categories are assigned? | 54.5% assigned never; varies by popularity |
| M9 | `m9_discovery_summary.py` | The whole arc | — |

Run any milestone to reproduce its number:

```bash
py m0_sample_stats.py
py m1_sample_full.py
# … through …
py m9_discovery_summary.py
```

Depending on the milestone, available execution paths include: (1) a **committed CSV**
fast path, (2) **regeneration** from the raw data if the CSV is missing, and (3)
a **friendly message** pointing at the missing dataset if neither is available.
Milestones that produce a chart also report whether that chart is *stale*
(drawn before the data changed) and, if so, point at `make charts`.

## Datasets

The two datasets offered by the challenge (both mined from public GitHub
repositories in July 2026):

| Dataset | Artifact | Scale | Paper |
|---|---|---|---|
| **SpecMine** (used) | `spec.md` (spec-driven development) | 471k specs / 73k repos | [arXiv:2608.25202](https://arxiv.org/abs/2608.25202) |
| **GitSkills** (scoped out) | `SKILL.md` (agent skills) | 3.8M files / 282k repos | [arXiv:2608.10906](https://arxiv.org/abs/2608.10906) |

SpecMine is used in two releases:

- **v1.1 sample** (`SAMPLE_SPECMINE_DATA`) — a small star-curated slice used by M0/M1.
- **v1.0 full** (`SPECMINE_DATA`) — the 10-table Zenodo release used by M2–M8.

The raw spec text (`specs.jsonl`) is a separate JSONL that the accessibility
extraction reads (the Parquet stores metadata, not the Markdown bodies).

See the challenge call at <https://2027.msrconf.org/track/msr-2027-mining-challenge>.

## Configuration

The datasets are **not** shipped in this repository. `db.py` resolves their
locations relative to the repository root (sibling folders) and can be
overridden with environment variables:

| Variable | Purpose | Default |
|---|---|---|
| `SAMPLE_SPECMINE_DATA` | v1.1 sample (13 tables) | `../specmine-official/data` |
| `SPECMINE_DATA` | v1.0 full (10 tables) | `../specmine-official/data/specmine/specmine-zenodo/data` |
| `SPECMINE_SPECS_JSONL` | decompressed `specs.jsonl` | `../specmine-official/data/specmine/specmine-zenodo/specs.jsonl/specs.jsonl` |

The doubled `specs.jsonl/specs.jsonl` is not a typo: the `specs.jsonl.gz` archive
decompresses into a `specs.jsonl/` folder holding the uncompressed `specs.jsonl`.
`SPECMINE_SPECS_JSONL` must point to the **full v1.0** file (≈3.2 GB, 470,795
specs) — the file that produced the committed `data/accessibility_requirements.csv` —
*not* the smaller v1.1 sample (28,583 specs) that also lives under
`specmine-official/specs.jsonl/`.

On Windows (PowerShell):

```powershell
$env:SPECMINE_DATA = "C:\path\to\specmine\v1.0\data"
$env:SAMPLE_SPECMINE_DATA = "C:\path\to\specmine\v1.1\data"
```

On Linux/macOS (bash):

```bash
export SPECMINE_DATA=/path/to/specmine/v1.0/data
export SAMPLE_SPECMINE_DATA=/path/to/specmine/v1.1/data
```

## Installation

Requires **Python 3.9+** and **git** (for the clone-classify clone step).

```bash
pip install -r requirements.txt
```

or `make install`.

## Usage

```bash
make run       # start the Streamlit walkthrough (M0–M8 + M9)
make test      # check the chart rules, then validate the app headlessly
make check     # chart rules only (alt text, dpi, contrast, no hardcoded numbers)
make charts    # regenerate all derived CSVs + charts from the dataset
make clone     # pre-clone the clone-classify sample (network-bound)
make classify    # run clone-classify (clone-if-needed + classify)
make clean     # remove __pycache__ caches
```

or `streamlit run app.py`.

## Derivation pipeline & reproducibility

Every number and chart is *derived* from the raw SpecMine files (Parquet +
`specs.jsonl`) through a three-stage pipeline; the intermediate artifacts are
committed so results can be checked without re-running the expensive stages.

| Stage | Input → Output | Script | Deterministic? |
|---|---|---|---|
| extract | `openspec_code_refs.parquet` → `data/taxonomy_e0.csv` | `taxonomy.py` | yes |
| extract | `specs.jsonl` + `spec_files.parquet` → `data/accessibility_requirements.csv` | `extract_accessibility.py` | yes |
| extract | `taxonomy_e0.csv` + `spec_files.parquet` + git clones → `data/classification_results.csv` | `clone_classify.py` | **no (git is mutable)** |
| chart | the CSVs / parquet → `data/*.png` | `chart_*.py` | yes (given its CSV) |

### The commands

`make charts` re-runs the whole chain in dependency order — `taxonomy.py`,
`extract_accessibility.py`, `clone_classify.py`, then the fifteen chart-generation scripts — using current inputs and reusing saved frame/sample artifacts where present. It can overwrite historical derived outputs; archive them before intentionally rerunning extraction or classification. It is the canonical
answer to "the data changed; make the pictures match."

`make clone` (≡ `py clone_classify.py --clone-only`) materializes the clone-classify frame and
sample if their CSVs are missing, then clones every sampled repository without
classifying. It exists because cloning ~150 repositories is slow and
network-bound and is best done separately (e.g. in the background). It is
idempotent — repositories already under `clones/` are reused, not re-cloned.

`make classify` (≡ `py clone_classify.py`) is the full clone-classify run: it clones the missing
repositories and classifies every sampled reference into one of six buckets
(`never`, `deleted_before_anchor`, `created_later`, `renamed`,
`alternative_path`, `other`), writing `data/classification_results.csv`.

### What is and is not deterministic

The two text-extraction stages are **fully deterministic**: given the same input
files they reproduce the same CSV. `taxonomy.py` is a pure function of each path
string (its `classify_path` is reused verbatim by M5 and M7 so the definition
cannot drift), and `extract_accessibility.py` applies a fixed vocabulary plus a
fixed "verifiable" rule (a `shall|must` imperative OR a measurable threshold) to
every non-empty line.

The **git-clone stage is not reproducible across time.** `clone_classify.py` clones each
sampled repository from `https://github.com/<owner>/<repo>.git`, and GitHub
repositories are *mutable*: commits are added, history is rewritten (force-push),
and repositories are deleted or renamed. Two runs that re-clone from scratch on
different dates can therefore classify the same `anchor_sha` differently — a
commit that is "created later" today can be "never" tomorrow if the branch was
deleted. Frame order also affects redraws; preserve the saved frame and sample.

- **Reused clones are not a preservation guarantee.** The script reuses repositories with a valid HEAD, without certifying completeness or immutability. Changed local clones, previously failed repos becoming available, and Git errors can affect reruns. Archive evidence before intentional reclassification.
- **`ALL_BRANCHES = True`.** The search uses recovered refs, not all historical or inaccessible branches. `never` means no addition detected for the resolved path. It is not proof of non-implementation or a demonstrated conservative bias.
- **A saved sample.** Reuse the committed frame and sample. Seed 42 alone does not stabilize unordered SQL output or reconstruct probabilities of inclusion.
- **Failures are recorded, not guessed.** A repository that cannot be cloned
  (deleted, renamed, made private, network error) is listed at the end of the run
  and excluded from the denominators.
- **The committed CSV records outcomes, not raw evidence.** `data/classification_results.csv`
  stores each reference's bucket and its `anchor_sha`, but not the commit SHAs that
  first added, deleted, or renamed the path (`classify()` discards them). The
  aggregate rates therefore reproduce from the committed CSV alone; auditing an
  individual classification — especially `never` (the dominant class), which is
  *negative* evidence (no commit adds the path) — requires re-running `clone_classify.py`
  with the clones.

### The clone-classify sample

`clone_classify.py` does not classify all 17,799 clean-path references — it classifies a
**stratified sample of repositories**. The frame joins `taxonomy_e0.csv` to
`spec_files` (for `repo_stars` / `repo_language`), buckets by stars (`0–9`,
`10–99`, `100+`), and draws a fixed number of repositories per bucket —
`TARGETS = {"0-9": 50, "10-99": 45, "100+": 57}` — allocated proportionally to
the dominant language within each bucket (largest-remainder). The draw uses a
fixed seed (`SEED = 42`), but exact redraws also depend on frame order. Saved frame and sample files preserve the actual selection. All 57 eligible 100+ repositories were selected, but five have no results. Overall, 137 of 152 selected repositories yielded 1,298 classified references. These are unweighted observed proportions, not a census of any complete star band or population estimates. Weighting requires star-band/language inclusion probabilities and nonresponse treatment.

## Chart accessibility, legibility and consistency

The fifteen figures are generated, not hand-tuned, and they all go through
`chart_style.py` — one set of type sizes, one palette, one way of writing a
title, a label and a footnote. The rules are executable: `make check`
(`check_charts.py`) fails when a figure breaks one of them.

| Rule | Why | Where |
|---|---|---|
| Alt text for every figure, embedded in the PNG (`Description`) and in `data/chart_alttext.json` | a screen reader gets the finding, not a file name | `chart_style.alt_text`, `check_charts.py` |
| The dashboard prints alt text; 14 walkthrough figures have tables, and the additional paper figure has a separate audit CSV | the numbers stay reachable without seeing the picture | `app.py`, `chart_tables.py` |
| Every palette colour ≥ 3:1 against white, and every filled shape carries a dark outline | WCAG 1.4.11 (non-text contrast): a segment boundary has to be perceivable | `chart_style.PALETTE`, `check_charts.py` |
| The two dominant classes add a hatch texture and every wide segment is labelled | WCAG 1.4.1 (use of colour): colour is never the only channel | `chart_style.CLASSES`, `chart_by_bucket.py` |
| Body text 11 pt, 200 dpi, figure width 7.4–10.6 in | readable in a ~1200 px container instead of upscaled or shrunk | `chart_style.apply_style` |
| No hardcoded result in a title, subtitle or note | a number typed into a title goes stale silently when the data changes; the checker parses the strings actually rendered | `check_charts.rendered_literals` |
| A staleness badge on every figure in the dashboard | "the data changed, the picture did not" is visible instead of silent | `chart_utils.CHART_SOURCES` |
| The M9 gallery lists every figure exactly once | the summary tab is the one screen with the whole arc; a chart added later cannot be forgotten there | `check_charts.gallery_pngs` |

Two honest limits. A six-class stack cannot satisfy 3:1 *between adjacent
fills* — 3:1 per step over six steps would need a 243:1 range — so the outlines,
the hatches and the direct labels are part of the design, not decoration. And
the figures are raster PNGs; the paper should re-render them as vector (`.pdf`)
from the same scripts if the venue requires it.

## Project structure

```
.
├── app.py                     # Streamlit walkthrough (M0–M8 + the M9 gallery)
├── m0_sample_stats.py … m9_discovery_summary.py   # the ten milestones
├── taxonomy.py                # path classifier → taxonomy_e0.csv
├── extract_accessibility.py   # accessibility scan → accessibility_requirements.csv
├── clone_classify.py                  # git-clone + classify → classification_results.csv
├── chart_*.py                 # CSV / parquet → PNG (one script per figure)
├── chart_style.py             # shared type sizes, palette, titles, save + alt text
├── chart_tables.py            # the table behind each figure (dashboard expander)
├── chart_utils.py             # chart dependencies (staleness) helper
├── check_charts.py            # figure rules: alt text, dpi, contrast, no frozen numbers
├── db.py                      # dataset paths
├── reasoning.md               # the line of reasoning (why each step)
├── reproduction-steps.md      # the research log (how to reproduce)
├── Makefile                   # install / run / test / check / charts / clone / classify / clean
├── requirements.txt
└── data/                      # committed CSVs + chart PNGs + chart_alttext.json
```

## Documentation

- [**reasoning.md**](reasoning.md) — the *why*: the line of reasoning, each
  milestone's question / data / criterion / result / meaning.
- [**reproduction-steps.md**](reproduction-steps.md) — the *how*: the research
  log written as a recipe.

## References

Challenge track: <https://2027.msrconf.org/track/msr-2027-mining-challenge>

**SpecMine** (Agarwal et al., MSR 2027):

```bibtex
@inproceedings{specmine2027,
  author    = {Agarwal, Shyam and Singhal, Anmol and Breaux, Travis and Vasilescu, Bogdan},
  title     = {SpecMine: A Large-Scale Corpus of Spec-Driven Development Artifacts},
  year      = {2027},
  publisher = {IEEE},
  url       = {https://arxiv.org/abs/2608.25202},
  booktitle = {Proceedings of the 24th International Conference on Mining Software Repositories},
  location  = {Dublin, Ireland},
  series    = {MSR '27}
}
```

**GitSkills** (Destefanis et al., MSR 2027) — the scoped-out dataset:

```bibtex
@inproceedings{gitskills2027,
  author    = {Destefanis, Giuseppe and Graziotin, Daniel and Vaccargiu, Matteo and Ortu, Marco},
  title     = {GitSkills: A Dataset of Agent Skills on GitHub},
  year      = {2027},
  publisher = {IEEE},
  url       = {https://arxiv.org/abs/2608.10906},
  booktitle = {Proceedings of the 24th International Conference on Mining Software Repositories},
  location  = {Dublin, Ireland},
  series    = {MSR '27}
}
```

## License

[Apache License 2.0](LICENSE).

The underlying datasets are released under their own licenses (SpecMine: CC BY 4.0,
with file contents under each source repository's license).

## Focused verification without re-cloning

```powershell
python -B chart_paper_gap.py
python -B chart_by_bucket.py
python -B check_charts.py
python -B -m unittest test_chart_paper_gap test_m9_block_segmentation test_m9_validation test_m9_review_context -q
python -B test_app.py
```

Use individual chart scripts to refresh images from fixed CSVs. Do not run `make charts` merely to edit wording: it also extracts data and runs mutable Git classification. Saved frame/sample files are essential because seed 42 alone does not stabilize an unordered SQL frame. Population estimates need star-band/language inclusion probabilities and nonresponse treatment; even the 100+ band has incomplete observed coverage.
