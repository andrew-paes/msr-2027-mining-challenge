# Reproduction steps: research record

## Reproduction scope

The paper and its editing and compilation files are not part of this repository and are not required to reproduce the analyses. The instructions below are restricted to the repository's data, scripts, results and methodological records.

## M8 pilot: technical review and bounded closure — 15/11/2026

Root for all relative paths in this section: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`. Canonical record: `docs/m8_audit_pilot_review.md`; protocol: `docs/m8_audit_pilot.md` (operational revision 1.2 frozen). Technical opinion v2 and statements/corrections in `docs/m8_pilot_parecer_tecnico_v2.md` and `docs/m8_pilot_adjudicacao.md`. Pilot closed as instrument development; no new human audit in this delivery.

1. Preserve submitted forms in `data/m8_audit_pilot_v2/{Andrew,Leticia}/respostas_{Andrew,Leticia}.csv`, snapshots and historical outputs. Do not regenerate distributed packages.
2. Run the checker below. It decodes initial JSON blocks, pairs commands by occurrence, compares return/timeout/stdout/stderr, checks forms/IDs/times and calculates hashes. It does not read labeled manifests or create human labels. All shared results matched; initial collection includes an additional clone per case. The source actually consulted by Andrew was not inferred from numbering.
3. Preserve the confirmed correction that Letícia completed the form on 15/11/2026, not 16/11, without changing original timestamps or inventing UTC. First version/numbering confirmed for both; both declared absence of specific prior knowledge, access to labels, mutual consultation and AI during original completion, as transmitted by the study lead.
4. Consult the statements received on technical opinion v2, with declared date 15/11/2026: P06/P07 adjudicated as `deleted_before_anchor`. Original transcriptions and later confirmations remain separate, including assistance only afterward for grammar, formatting and textual coherence. Do not request confirmation of the same items again.
5. Use operational revision 1.2 to document the developed rules: incoming rename does not override subsequent explanatory deletion without conflict; removal at the anchor is part of the inclusive definition. P03 remains indeterminable. Do not calculate pilot precision/kappa/CIs or apply these rules retrospectively to automated outputs.
6. Follow the approved scope: RQ1 central and RQ2 descriptive of procedure-assigned categories, with no new human audit or draw of 80 cases. Continue writing and bibliography, without M9 or RQ changes. Any validation on new cases is future work with its own plan.

Run at the absolute root above:

```powershell
python -B check_m8_pilot_review.py
python -B -m unittest test_m8_pilot_review test_m8_audit_pilot test_research_questions -v
python -B check_research_questions.py
git diff --check
```

The preserved diagnostic is `data/m8_audit_pilot_review_20261115.json`, from the technical stage before the statements. To reproduce without writing, compare the printed JSON with that file (includes hashes). For a new copy use `--output` with a new absolute path; overwriting is refused. Execution is offline, without cloning/classification or form changes. Tests verify reconciliation and preservation, not judgment correctness. Completed adjudication is in the separate document, not the diagnostic JSON.

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**Frozen RQs — version 1.0 (2026-11-15). Source: `docs/research_questions.json`.**

**RQ1 — primary, reference-level census**

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2 — secondary, descriptive/preliminary**

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Accessibility/M9 is outside the short paper's RQs. Historical categories do not establish implementation failure; popularity is not maturity.
<!-- END FROZEN RESEARCH QUESTIONS -->

> Companion: `reasoning.md` explains the line of reasoning: the *why* behind each milestone (M0–M8), with the charts and the decisions. Each **M#** section below is the *how* (the recipe) of the same-numbered milestone in `reasoning.md`.

This document is written like a recipe: first the ingredients (the data sources, tools, and access I needed, and why each one was necessary), then the method (the concrete steps I performed, in order). Each step is told in prose and is followed by a bullet list of the data source, the commands, and the output, so that another person can reproduce the analysis and regenerate every result. The installation and configuration commands live in the README; the scripts live in this repository.

The project explored **GitSkills** (agent skills) and **SpecMine** (spec-driven development), then scoped traceability to SpecMine/OpenSpec because the available fields support measuring reference presence at the anchor for tasks marked complete. This does not measure whether functionality was implemented or establish novelty. GitSkills is out of scope here; the historical milestones below concern SpecMine.

## Current status and how to read the records

As of 15/11/2026, the short paper uses reference-level census RQ1 and descriptive/preliminary historical RQ2, with two figures and no new human audit. Pilot closed as instrument development. Accessibility/M9 is a separate line of work, not a short-paper result. The Method sections and M8 results below are historical execution records: older language about real files, proven implementation or maturity is not a current conclusion. Consult the results draft and RQ contract for units and limitations. Do not silently recalculate labels or historical classification.

### Current verification without modifying results

At the absolute root above, run `python -B check_research_questions.py`, `python -B check_charts.py` and `python -B -m unittest test_chart_paper_gap test_m8_sample_coverage test_m8_pilot_review test_m8_audit_pilot test_research_questions -v`. These commands do not require cloning/classification. The coverage table is derived from preserved CSVs, not new collection.

**Consolidation performed on 15/11/2026:** reasoning/README openings, scope contract, bibliography schedule and M9 separation synchronized; `C:\Users\andre\Downloads\MSR 2027\Historinha.md` and `C:\Users\andre\Downloads\MSR 2027\Arco.md` updated. External originals and hashes of nine inputs preserved in `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\document_alignment_20261115`. External files do not appear in the repository's git diff. Two figures regenerated with editorial changes only and inspected; coverage table generated and tested. Passed 14 tests, 189 chart checks and RQ verification; source hashes and 30 technical-diagnostic inputs checked. No cloning, reclassification, new human evaluation or commit/push. Full-text reading, official submission rules and legibility at typeset size remain pending; local review does not establish novelty.

### Editorial regeneration from preserved sources

Run only `python -B chart_paper_gap.py`, `python -B chart_by_bucket.py` and `python -B m8_sample_coverage.py` when derived outputs need updating. The first two write images (the first also writes the census table); the third writes the CSV/Markdown coverage table. Check source hashes before/after. Do not use `make charts` for this purpose: it also performs extraction and mutable classification.

## Reproduce the milestones (command checklist)

**Full historical rerun, not a mandatory short-paper checklist.** M6/M9 are separate exploration; `make charts` and `clone_classify.py` may access the network and replace classifications. For the current delivery, use the focused commands above.

Each milestone is a standalone script that prints its number and, where relevant, the chart it uses. Run them in order; the expected result is the comment on each line:

```powershell
py m0_sample_stats.py   # skew 11.4
py m1_sample_full.py    # 6.1% specs / 89% PRs
py m2_pivot.py          # 5,992 merged / 0 rejected
py m3_census.py         # 34,227 = 10.3%; 17.7% change_proposal vs 9.0% archived
py m4_discovery.py      # 0 / 1 / 2 / NULL
py m5_taxonomy.py       # 91% relative/bare forms with extensions
py m6_accessibility.py  # 27.1%
py m7_calibration.py    # 15.2% vs 94.8%
py m8_bridge.py  # 54.5% never / inversion / a11y
py m9_discovery_summary.py  # the 14 charts, in M0 -> M8 order
```

Regenerate every chart (and the CSVs that feed them) with `make charts`; pre-clone the clone-classify sample with `make clone`; run the full clone-classify classification with `make classify`; re-check the figure rules (alt text, dpi, contrast, no frozen numbers) with `make check`. The README "Derivation pipeline & reproducibility" records which stages are deterministic and which are not (the git-clone stage is not reproducible across time).

## Ingredients

**SpecMine Parquet files** (`data/*.parquet`). The spec-driven-development dataset, with `spec_files`, `spec_content_features`, `spec_links`, `openspec_artifact_files`, `openspec_code_refs`, `pull_requests`, `pr_files`, and the Kiro tables. It was necessary as the source of the specs, the tasks they declare, and the code references that link them. Two releases are used: the **v1.1 sample** (`SAMPLE_SPECMINE_DATA`) for the M0/M1 steps, and the **v1.0 full** (Zenodo, 10 tables, `SPECMINE_DATA`) for everything from M2 onward.

**SpecMine raw spec text** (`specs.jsonl`). The Parquet tables store metadata but not the full Markdown body of each spec; the body lives in this JSONL file, keyed by `file_url_sha16`. It was necessary because the accessibility analysis could not rely on any pre-computed feature, so the text itself had to be mined.

**DuckDB.** A single query engine that reads the Parquet files directly, letting me write plain SQL over the dataset without a separate ETL step.

**Python 3.9+ with pandas, scipy, streamlit, and matplotlib.** pandas to manipulate tabular data, scipy for the descriptive statistics and the Shapiro-Wilk test, streamlit for the dashboard, and matplotlib for the charts. Each was necessary for a specific part of the analysis.

**git.** clone-classify clones each sampled repository and inspects its history locally (`git log`, `git ls-tree`) rather than through the GitHub API, so the classification does not depend on API rate limits.

## Method

### M0: Sample stats: strongly right-skewed data

To establish the shape of the data before any inference, I summarised the SpecMine v1.1 sample. I wrote `m0_sample_stats.py`, which reads `spec_content_features.n_lines` through DuckDB and writes `data/sample_stats.csv`. The spec length `n_lines` has a mean of 90.8 and a median of 56.0, and is strongly right-skewed (skew 11.4, computed on the full sample; the Shapiro-Wilk test is limited to n ≤ 5000), with a Shapiro-Wilk p-value near zero. The data is strongly right-skewed and far from normal, which is why every later test is non-parametric and why I never assumed normality.

**Data and commands:**

- **Data source:** the SpecMine v1.1 sample (`spec_content_features`).
- `py m0_sample_stats.py`: prints the summary and writes `data/sample_stats.csv`.
- Output: `data/sample_stats.csv`; chart `data/chart_m0_sample.png`.

### M1: Sample vs full: the sample is a thin slice

Before running the census, I checked whether the v1.1 sample is representative of the full v1.0 release. I wrote `m1_sample_full.py`, which counts rows in four tables in both releases through DuckDB. The sample holds 28,583 specs (6.1% of the full 470,795) and 7.0% of the code references (30,435 vs 435,401) and 10.8% of the traceability links (261,032 vs 2,421,323); but its pull-request layer is nearly complete at 5,335 (89.0% of the full 5,992). The sample is a thin, star-curated slice of specs yet almost complete for pull requests, so the census and every later population-level claim had to run on the full release, not the sample. The composition also diverges: 51.5% of the sample's specs are `archived` versus 33.3% of the full's, so the star-curated slice over-represents archived specs.

**Data and commands:**

- **Data source:** the v1.1 sample and the v1.0 full (`spec_files`, `openspec_code_refs`, `spec_links`, `pull_requests`).
- `py m1_sample_full.py`: prints sample, full, and the percentage for each table.
- Output: chart `data/chart_m1_sample_full.png`.

### M2: The pivot: scope to the traceability question

With three candidate questions on the table: Q1 (does a checked-off task actually ship as code?), Q2 (what accessibility requirements do specs state, and how verifiable are they?), and Q3 (do humans reject spec changes in review?). I checked which one the data could actually answer. I wrote `m2_pivot.py`, which reads `pull_requests.is_merged`: all 5,992 spec-touching pull requests are merged (`is_merged = 1`), so there are no rejected or closed pull requests to observe, and the review question (Q3) cannot be answered from this corpus. Q1, traceability, is the one the data supports, and it became the study.

**Data and commands:**

- **Data source:** `pull_requests` (SpecMine v1.0).
- `py m2_pivot.py`: prints the `is_merged` distribution.
- Output: chart `data/chart_m2_pivot.png`.

### M3: Census: the gap exists at scale

To measure the traceability gap at population level, I wrote `m3_census.py`, which groups `openspec_code_refs` by `exists_at_anchor` among the references marked done with a resolvable anchor (`task_done = 1 AND anchor_sha IS NOT NULL`). Of the 332,168 such references, 34,227 (10.3%) are marked done but have no code at the anchor commit (`exists_at_anchor = 0`); 297,822 (89.7%) are present, and 119 (0.0%) are ambiguous (`exists_at_anchor = 2`). The gap is a population-level phenomenon, not a sample artifact.

I also asked where the gap concentrates, by recovering each reference's spec lifecycle role from the directory of its tasks.md (spec_role is a pure function of the path: spec_files stores only spec.md, never tasks.md). The missing rate is 17.7% for active changes (9,062 of 51,174) versus 9.0% for archived changes (25,159 of 280,869); living has no references because tasks.md exists only under openspec/changes/. So the gap is a property of the change-proposal workflow: it is largest while a change is still open and smaller once it is archived.

**Data and commands:**

- **Data source:** `openspec_code_refs` (SpecMine v1.0).
- `py m3_census.py`: prints the `exists_at_anchor` distribution.
- Output: chart `data/chart_census.png`.

### M4: Discovery: `exists_at_anchor` is not binary

While running the census I noticed the outcome column is not the binary it is documented to be. I wrote `m4_discovery.py`, which groups `openspec_code_refs` by `exists_at_anchor` over the whole table: it takes 0 (51,979), 1 (361,083), 2 (130, in five repositories), and NULL (22,209); NULL occurs exactly when `anchor_sha` is NULL (all 22,209 NULL rows have a NULL anchor). The data dictionary describes the column only as "1 if existed", so documenting its actual 0/1/2/NULL semantics is itself a data-quality contribution.

**Data and commands:**

- **Data source:** `openspec_code_refs` (SpecMine v1.0).
- `py m4_discovery.py`: prints the `exists_at_anchor` distribution and the NULL/anchor correlation.
- Output: chart `data/chart_m4_discovery.png`.

### M5: Taxonomy: real file or path noise

Before treating "done but missing" as genuine absence, I had to rule out malformed paths. I wrote `taxonomy.py`, whose `classify_path()` labels each `task_done = 1 AND anchor_sha IS NOT NULL AND exists_at_anchor = 0` code path by shape (clean relative path (`relative_ext`), bare filename (`bare_ext`), or non-file (`glob`, `absolute`, `relative_noext`, `bare_noext`, `empty`)) writing `data/taxonomy_e0.csv`. Of the 34,227 references, 17,799 are clean relative paths and 13,326 are bare filenames (91% are genuine file references) while 3,102 are non-file (2,041 globs, 807 extension-less, 254 absolute). The "missing" is real absence, not path noise.

**Data and commands:**

- **Data source:** `openspec_code_refs` (SpecMine v1.0).
- `py m5_taxonomy.py`: prints the three-level split (regenerates `taxonomy_e0.csv` via `taxonomy.py` if missing).
- Output: `data/taxonomy_e0.csv`; chart `data/chart_taxonomy.png`.

### M6: Accessibility: verifiable requirements

Because none of the 39 structural features is an accessibility flag, I mined the raw spec text. I created `extract_accessibility.py`, whose `main()` function streams `specs.jsonl` and whose `extract_lines()` helper splits each spec into non-empty lines, checking every line against an `ACCESSIBILITY_PATTERNS` list: a vocabulary of high-precision terms grouped into categories (WCAG, Section 508, and ADA for compliance; screen reader, assistive technology, alt text, and ARIA for assistive technology; keyboard navigation and focus management for interaction; contrast ratio and colorblind for visual; a11y and accessibility for general), each written as a word-boundary regular expression. I matched `aria-` and the uppercase `ARIA` instead of the bare substring aria, to avoid matching words like variables and criteria. The spec text is read from a path resolved relative to the repository root, overridable with the `SPECMINE_SPECS_JSONL` environment variable. I ran it with the command `py extract_accessibility.py`, which wrote each match to `data/accessibility_requirements.csv` with the repository, path, tool, category, matched term, and requirement text. This produced 97,883 requirement lines across 10,717 repositories at full scale, each annotated with a per-line "verifiable" flag (an imperative `shall`/`must` or a measurable threshold such as a contrast ratio, a WCAG level, or a number with a unit); 27.1% (26,529) are verifiable. Formal spec tools state verifiable accessibility requirements far more often: openspec 37.0% and speckit 35.6% versus docs_embedded 8.9% and root_bare 12.9%. To keep precision, "ADA" is matched only as the full phrase "Americans with Disabilities Act" (a bare `ADA` collides with the Cardano token), and bare "caption"/"transcript" were dropped (they are dominated by UI labels and AI-session transcripts).

**Data and commands:**

- **Data source:** the raw spec text in `specs.jsonl`; the full version is `specs.jsonl.gz` on Zenodo, not on Hugging Face.
- `py extract_accessibility.py`: mined the text and wrote the matches.
- `py m6_accessibility.py`: prints the verifiable share by tool.
- Output: `data/accessibility_requirements.csv`; chart `data/chart_accessibility.png`.
- To regenerate from the full dataset: decompress the full `specs.jsonl.gz`, set `SPECMINE_SPECS_JSONL` to its path, and re-run the command.

### M7: Calibration: how much is rename

Before attributing absence to non-implementation, I measured how much of the "missing" could simply be a path written differently from where the code actually lives. I wrote `m7_calibration.py`, which reuses `classify_path()` from `taxonomy.py` on the references that DO resolve (`exists_at_anchor = 1`) and compares each `resolved_path` to its written `code_path`. Among clean relative paths, 15.2% resolve at a different path than written: the rename/normalization burden the next layer must recover. The 94.8% for bare filenames is tautological (a bare name always gains a directory when resolved), so it is reported only as a caution, never as a finding.

**Data and commands:**

- **Data source:** `openspec_code_refs` (SpecMine v1.0), `resolved_path` vs `code_path` for `exists_at_anchor = 1`.
- `py m7_calibration.py`: prints the mismatch rate by path shape.
- Output: chart `data/chart_m7_calibration.png`.

### M8: Design the clone-classify sample (never / deleted / renamed)

To estimate how many of the "done but missing" references are truly never implemented (after accounting for renames, alternative paths, and code that landed later) I scoped the population to the cleanest candidates and designed a stratified sample. The population is the 17,799 references whose `code_path` is a clean relative path with a file extension (`relative_ext`) and whose `exists_at_anchor` is 0, spanning 2,536 repositories, 6,834 `tasks.md` files, and 15,984 distinct paths. I left the 13,326 bare filenames (`bare_ext`) out of this layer because a bare name does not say where the file should live, so an absent match carries uncertainty about whether the resolver searched the whole tree; they are reported as a limitation. I chose the repository as the sampling unit rather than the reference, because the expensive work (reconstructing the `tasks.md` history and finding each path's first commit) is per repository and per artifact: the same `tasks.md` serves several references, so sampling references would spread the cost across repositories and repeat work, while sampling repositories and analysing all their missing references is cheaper and respects the nesting of references inside repositories that already motivates the hierarchical model. I stratified by maturity and language. Maturity (repository stars, bucketed 0–9, 10–99, and 100+) separates serious projects from tutorials and abandoned repositories: 92% of repositories sit in the 0–9 bucket, so without stratification the sample would be dominated by throwaway repositories where "never implemented" is the expected outcome of abandonment rather than a real gap. Language controls ecosystem bias, since path conventions differ by ecosystem (for example `.ts` versus `.tsx`, `src/` versus `lib/`) and could confound the rate. I did not stratify by `spec_tool`, because `openspec_code_refs` is OpenSpec-only, so the tool is constant. I also counted forks and templates: there are no forks and only 18 templates (0.7%), so they can be reported separately or excluded with little effect. For execution I cloned each repository once and used local git rather than the GitHub API (`git log -p -- <tasks.md>` reconstructs when each checkbox changed, and `git log --all --diff-filter=A -- <code_path>` finds the first commit of a path, with `git log --follow` for renames), which avoids the API rate limit (only the clone uses the network) and provides rename detection the API does not offer cheaply. I ran a feasibility test on three repositories, one per star bucket, to measure clone time and per-reference analysis time, then drew a stratified sample of 152 repositories (a census of the 57 repositories with 100+ stars, 45 of the 147 with 10–99, and 50 of the 2,332 with 0–9), oversampling the serious tier so the paper can report the "never implemented" rate by maturity. The draw is random but reproducible. Each stratum is a star bucket crossed with a language. The bucket quotas are fixed by design (TARGETS: 50, 45, and 57 repositories, 152 in total); within each bucket, `allocate_proportional()` splits the quota among languages in proportion to the number of repositories per language, using a largest-remainder rule so the seats sum exactly to the quota; and within each (bucket, language) stratum, `draw_sample()` picks repositories at random without replacement with `DataFrame.sample(k, random_state=SEED)` (`SEED = 42`). The 100+ bucket is a census (57 of 57), while the 10–99 and 0–9 buckets are sampled (45 of 147, about 30.6%; 50 of 2,332, about 2.1%). Because the seed is fixed, the same `taxonomy_e0.csv` frame always yields the same 152 repositories, and the drawn sample is cached in `data/classification_sample.csv` and reloaded on later runs instead of being redrawn. The only time-dependent step is the clone, not the sampling: GitHub is mutable (repositories get deleted, renamed, or force-pushed), so re-cloning from scratch at a later date can differ, while re-running `make classify` on the frozen clones under `clones/` reproduces the classification exactly.

**Data and commands:**

- **Data source:** `data/taxonomy_e0.csv` joined to `spec_files` (`repo_stars`, `repo_language`, `repo_is_template`, `repo_fork`).
- Stratification frame: 17,799 refs / 2,536 repos; by stars 0–9 (2,332 repos, 15,945 refs), 10–99 (147 repos, 1,162 refs), 100+ (57 repos, 692 refs); top languages TypeScript (1,021 repos), Python (464), Go (196), Rust (169), JavaScript (148).
- Feasibility test (done): `git clone` of three repositories (one per star bucket) took 4.6–50 seconds each; `git log -p -- <tasks.md>` reconstructs the tasks.md history, and `git log --all --diff-filter=A -- <code_path>` returns empty when the file was never committed. 113 of the 17,799 relative paths (0.6%) carry a `./` or `../` prefix (artifact-relative rather than root-relative) and need resolving against the tasks.md directory.
- Pilot classification (done, 3 repos / 423 refs): created_later 186 (44%), never 171 (40%), deleted_before_anchor 53 (13%), renamed 10 (2%), other 3 (0.7%), alternative_path 0. "created_later" dominating suggests implementation lag more than abandonment: a finding worth foregrounding. Fix: a file deleted in the anchor commit itself (same timestamp) is "deleted_before_anchor" (the check uses `<=`), not "other".
- Full sample (done, 152 repos / 1,298 refs across 137 successfully cloned repos): never 707 (54%), deleted_before_anchor 383 (30%), created_later 120 (9%), renamed 53 (4%), other 35 (3%), alternative_path 0. The pilot's "created_later 44%" was an outlier of three dense repositories; at full scale "never" dominates, so 84% (never + deleted) are genuinely absent from the final code at the anchor, and "created_later" is a minority (implementation lag, not the main story). 15 repositories failed to clone (deleted/private since the July 2026 snapshot: a survivorship bias, concentrated in large repos); "other" (35) is concentrated in the 100+ bucket (30), consistent with force-pushed anchors; "alternative_path" stayed 0, so the ~15% path-normalization seen among resolving references (exists=1) does not carry over to non-resolving ones (exists=0).
- Chart (done): `python chart_by_bucket.py` writes `data/chart_by_bucket.png`, a stacked bar of the classes by star bucket with `never` (red) and `deleted_before_anchor` (orange) highlighted, making the maturity inversion (R3) visible.
- Commands: `py clone_classify.py --clone-only` (pre-clone), `py clone_classify.py` (classify), or `make clone` / `make classify`.
- Reproducibility: the classification is consolidated in the committed `data/classification_results.csv` (repo_name, code_path, anchor_sha, classification, alt_path, star_bucket), so the aggregate numbers reproduce without re-cloning; the clones under `clones/` (gitignored, regenerable via `make clone`) are only needed to regenerate that CSV from scratch. The sample draw is seeded (`SEED = 42`); the clone is the only time-dependent step. The CSV records each reference's classification **outcome**, not the raw git evidence behind it: the commit SHAs that first added, deleted, or renamed a path are discarded by `classify()`, so auditing an individual classification (especially `never`, which is negative evidence: no commit adds the path) requires re-running `clone_classify.py` with the clones.

## M8: Results (clone-classify outcomes)

**Historical record, superseded interpretations.** Expressions below such as “genuinely absent,” “never written,” “maturity” or population estimation are not current conclusions. RQ2 describes unweighted automated labels; current definitions and numbers are in `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\short_paper_results.md`. The initial three-repository automated pilot is not the seven-case human pilot.

**R1: Overall distribution.** Of the 1,298 classified "done but missing" references (137 repositories cloned successfully), the outcomes are: never 54.5% (the task was checked off but the referenced code file was never committed on any branch), deleted_before_anchor 29.5% (the file was written and then removed before the anchor commit), created_later 9.2% (the file appeared in a commit after the anchor), renamed 4.1%, other 2.7% (anchor missing due to force-push), and alternative_path 0%. The central result: 84% of "done but missing" references are genuinely absent at the anchor commit: either never written (54.5%) or written then removed (29.5%). Implementation lag (created_later) accounts for only 9.2%.

**R2: Robustness to nesting.** References are nested in repositories, so a few dense repositories could skew the aggregate. The median per-repository never rate is 66.7% (mean 55.7%), above the raw 54.5%, and never appears in 102 of 137 repositories (74%). Both metrics are reported as complementary: 54.5% estimates the reference population, 66.7% describes the typical repository and confirms the result is not driven by dense outliers.

**R3: The composition inverts with maturity.** By star bucket:

| Bucket | never | deleted | created_later | renamed | other |
|---|---|---|---|---|---|
| 0–9 | 40.9% | 46.2% | 8.1% | 4.9% | 0.0% |
| 10–99 | 56.4% | 29.8% | 11.7% | 1.0% | 1.0% |
| 100+ | 58.8% | 21.9% | 7.6% | 6.4% | 5.3% |

never vs deleted inverts with maturity: in 0-star repositories (abandoned/experimental), deleted_before_anchor (46.2%) dominates never (40.9%), consistent with high churn; in 10+ repositories, never (~57%) dominates deleted (~22–30%), i.e., genuine non-implementation. other rises to 5.3% in the 100+ bucket, consistent with more force-push activity in mature repositories.

**R4: Alternative-path asymmetry.** Calibration showed ~15% of clean relative-path references (exists_at_anchor=1) resolve to a path different from the written one. Among unresolved references (exists_at_anchor=0), alternative_path is 0% across the entire sample. Path normalization explains part of the resolved cases but none of the unresolved ones: absence at the anchor is not a path artifact.

**R5: Measurement threats.** 15 clone failures (repositories deleted/private since the July 2026 collection), concentrated in larger repositories: a survivorship bias that likely underestimates never in mature projects. git log --follow is conservative for renames (a D+A refactor of foo.ts→foo.tsx is not reported as R), so renamed is a lower bound. other (2.7%) is reported separately and not summed into the other classes.

## M8: Accessibility × implementation (exploratory bridge)

To ask whether repositories with accessibility requirements tend to leave more of their "done but missing" references genuinely unimplemented, I joined `data/accessibility_requirements.csv` (repositories with accessibility requirements in their specs) to `data/classification_results.csv` (the classified references). The intersection is substantial (56 of the 137 cloned repositories (41%) carry accessibility requirements), so the bridge is viable as a descriptive comparison. At the reference level, the never rate is 60.4% for repositories with accessibility requirements versus 41.5% for those without; the full distribution shows the gap is driven by never (60.4% vs 41.5%) at the expense of created_later (4.5% vs 19.7%), with deleted_before_anchor similar (27.8% vs 33.2%). Because accessibility correlates with maturity and maturity correlates with never (R3), I checked the effect within each star bucket, and it persists everywhere: +22.9 percentage points in 0–9 stars, +23.1 in 10–99, and +6.7 in 100+, so maturity does not explain the difference. This is descriptive and repository-level (accessibility is detected in the specs while never is measured on the tasks, so it is not a task-level or causal claim), and the smaller gap in the 100+ bucket (6.7 points) suggests mature projects take accessibility more seriously, itself a small finding.

**Data and commands:**

- **Data source:** `data/accessibility_requirements.csv` joined to `data/classification_results.csv` on `repo_name`.
- `py m8_bridge.py`: prints the classification, the maturity inversion, and the bridge.
- Read-only aggregation (no new file); charts `data/chart_by_bucket.png`, `data/chart_bridge.png`, and `data/chart_bridge_repo.png`.

## M9: prospective vocabulary validation, before traceability analysis

This section corresponds to the M9 validation section in `reasoning.md`. The design and decision rule were written before human labeling. The English codebook is in `docs/accessibility_codebook.md`; it anchors the eight categories in the four WCAG 2.2 principles and records primary sources, including Bi et al. (TOSEM 2022), the reference that replaced the duplicate PDF. The papers contextualize the construct but do not empirically validate the existing regexes.

### Data, scope and commands

Working directory: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`.

Inputs: the existing `data/accessibility_requirements.csv` and raw `specs.jsonl` content, at the path configured by `SPECMINE_SPECS_JSONL` or the default in `extract_accessibility.py`. There is no need to regenerate the CSV or change the extractor. No new dependencies.

```powershell
Set-Location -LiteralPath 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge'
python -B -m unittest test_m9_validation -v
python -B m9_vocab_sample.py
python -B m9_recall_sample.py
# Only after complete human labeling:
python -B m9_analysis.py
```

The default is `--tool openspec`. For supplementary all-tool calibration, use `--tool all` **in both samplers** and different output paths with `--output`; run the analyzer with corresponding `--positive` and `--negative`. This supplement does not expand the traceability question's OpenSpec scope. The negative sample is stratified by tool when there is more than one; in OpenSpec the tool is constant. `--size` controls the target (100 and 200 by default), and coverage minimums may increase actual size.

Outputs: `data/m9_vocab_sample.csv`, `data/m9_recall_sample.csv` and same-named `.json` manifests with seed 42, sizes, strata, input hashes and a digest of nonhuman fields. Existing files are protected against overwriting, even without labels; for a new experiment use new paths without deleting the previous round. JSONL is streamed; the negative sample uses reservoir sampling, retaining at most the target per tool before final subsampling. Detection lines and raw text must agree; discrepancies or repeated specs block generation.

### Human labeling

1. Read the codebook before opening samples for labeling.
2. Fill in `label` with `0` or `1` and `comment` when necessary. For every `1`, fill in `human_categories` with one or more of the eight categories, separated by `;`; for `0`, leave human categories empty. Do not change text, identifiers, detected categories, weights or other machine fields.
3. Optionally, a second independent reviewer fills in `label_2` and `comment_2`. Measure agreement and kappa before adjudication; project criterion κ≥0,7. Archive initial judgments. If adjudicating, retain another copy; kappa after replacing initial labels is not original reliability.
4. Run `m9_analysis.py` only after completing the round. Missing/invalid `label` fields, inconsistent human categories and changes to frozen fields block analysis. Complete absence of a second reviewer is allowed but does not authorize claims of inter-rater reliability. A partially labeled second column blocks analysis.

Do not filter by `verifiable`: the `shall`/`must` or threshold rule is exclusive to M6. Detection reproduces the existing prefilter and eight categories, preserving exclusions of standalone `accessible`, ambiguous Ada/ADA and standalone `caption`/`transcript`. The human label depends on the requirement's meaning, not the presence of a modal or regex term.

### Denominators, intervals and decision

Overall precision weights each stratum by its number of detected population lines. Precision strata are complete category sets by tool, hence disjoint, with at least three examples per category when available. Deduplication is by spec/line, not text. Category proportions overlap.

In the negative sample, the denominator is the number of nonempty undetected lines in eligible specs, including headings, prose, tables and code. The proportion of `1` in this sample estimates false negatives among negatives, not recall. The analyzer estimates `TP = Σ N_positivo,h × precisão_h` and `FN = Σ N_negativo,j × proporção_positiva_humana_j`, and calculates `TP/(TP+FN)`. Category recall uses human categories, including undetected terms.

Stratum-level binomial proportions receive Wilson 95% intervals. For weighted aggregates and recall, bounds are propagated monotonically from Wilson with Bonferroni adjustment across strata. Wilson is not applied to estimated counts. Approximate 95% envelopes are report-specific, not simultaneous across all categories, without adjustment for spec/repository dependence or finite-population correction (fully enumerated strata are exact). Raw sample precision and its category-level Wilson intervals appear only as unweighted diagnostics, not substitutes for population estimates. Zero observed false negatives does not prove perfect recall.

Rule fixed in code before labeling, applied to unrounded weighted precision: **≥80% proceed; ≥60% and <80% tighten weaker categories and resample; <60% rethink**. The denominator is the total number of detected lines in the audited universe. The script prints the recommendation without changing vocabulary. No recall approval threshold was predefined. The precision result does not yet authorize task-level M9. This validation involves human sampling and does not introduce p-values into census analyses.

### Required limitations for academic validation

**Conditional, not global recall:** the negative sample includes only specs with at least one prior detection. Specs entirely ignored by the vocabulary have zero probability of entering the audit, even when they contain uncovered accessibility requirements. Results therefore do not estimate global corpus recall.

**Bridge with `never`:** validation does not directly estimate repository-exposure false negatives or the direction/magnitude of association bias. This audit alone does not permit concluding that the observed difference is conservative. Additional validation of specs without detection and repository aggregation is necessary. The unit in this delivery is a spec line, not a task; task validation is still required.

No 9.4 association is executed by these scripts. The complete `docs/m9_analysis_plan.md` record must be fixed and committed before that analysis. M8/M10 renumbering and bridge migration remain pending in a separate delivery. Earlier milestone historical sections were preserved without reinterpreting old results as vocabulary validation.

### Preparation execution record, 14/11/2026

- Tests: 11 passed in `python -B -m unittest test_m9_validation -v`, using synthetic data only.
- Precision: 100 lines sampled from 31.792 detected OpenSpec lines, in 43 disjoint strata. Sample category coverage (overlapping, hence not additive): assistive_technology 51, compliance 35, general 39, interaction 33, media 1, motor_cognitive 11, semantic 28, visual 17. The `media` universe contains only one line in this subset, fully included.
- Recall: 200 lines sampled from 933.522 eligible negative lines, in the 9.173 OpenSpec specs with at least one detection; one tool, hence one negative stratum.
- Preparation integrity: human fields then empty, no overlapping keys between samples, detector correspondence and both manifest digests checked. `extract_accessibility.py` unchanged.
- Reproduction: both samplers repeated with `--output` in a temporary directory; CSVs identical to originals by SHA-256.
- Expected preparation block before label application: `python -B m9_analysis.py` exited with code 2, reporting 100/100 pending precision labels. No precision, recall or approval decision was calculated for real data.
- `git diff --check` passed. No commit was created automatically.

### Labeled round 1: reproduction, result and review decision

Labels were supplied by the researcher and applied while preserving machine fields. Precision had 100 explicitly judged keys; in the negative sample, four positives were supplied and the other 196 lines received `0` by explicit instruction. There was no second coder. `data/m9_user_labels_provenance.json` records origin and hashes; `data/m9_labels_before_user` contains prelabeling CSVs. The application helper script was removed at the researcher's request; its historical hash does not imply that the script is currently available.

To reproduce the closed result, run `python -B m9_analysis.py` with the original labeled CSVs. Full output was saved in `data/m9_round1_analysis.txt`. The command `python -B -m unittest test_m9_validation -v` checks code with synthetic data without modifying human judgments.

Result: weighted precision **54,00%** (17.168,30 estimated TP / 31.792 detected lines; approximate propagated bounds 14,22% to 88,31%). Conditional recall **47,90%** (TP / [TP + FN], with estimated FN of 18.670,44; bounds 5,47% to 86,89%). Sample proportions are 78/100 and 4/200, respectively, but do not replace the defined estimators. The fixed verdict is **rethink**, without changing the rule after observing results.

**Reviewer's account:** after the results, the researcher explained that he conservatively applied rule 6 (unresolved doubt receives `0`), although rule 2 allows tests and substantive prose without `shall`/`must`. In his reading, six negatives are clear errors and 16 are borderline, several likely positive; he considers it likely that this conservatism lowered the estimate below true precision. His diagnosis separates six homonym/incidental/sense errors (A), six tests/preconditions (B), five headings exposing the line-versus-block issue (C) and five contextual cases (D). He also suggests evaluating context for `role=` and NVDA without implementing changes before review. The first-person justification and details of the 22 lines are in `docs/m9_round1_review.md`, referenced by the M9 analysis and decision log in `reasoning.md`.

**Methodological status:** the account is attributed to the reviewer, not presented as completed adjudication or newly calculated precision. Retain the six errors as his declared assessment without automatically turning the other 16 positive. Unweighted counts do not determine variation in weighted precision; headings may remain negative under the line unit. Preserve both levels of record in future review.

Next step: recover context from the same JSONL and check text/key; create a separate artifact with original judgment, consulted context, revised proposal, categories, justification, reviewer, date and human decision. Do not overwrite originals or automatically turn tests/headings positive. Review coding policy consistently, not just correct selected negatives. Line and block must have distinct assessments; changing units requires new boundaries and denominators. The current 300 lines will be diagnostic/development material, and a revised version will have a new validation sample after definitions are frozen.

The prepared commit postdates labeling: it documents the round and review decision, not retrospective preregistration. Analysis 9.4 remains blocked, recall is not global and there is no conclusion that the bridge is conservative. No label was adjudicated in this documentation update.

### Bilateral contextual review package: execution and reproduction

This section is the preparation recipe for the bilateral review described in the M9 analysis in `reasoning.md`. It does not repeat the 22-case table retained in `docs/m9_round1_review.md`.

**Inputs:** `data/m9_vocab_sample.csv` and its manifest; the A–D table in `docs/m9_round1_review.md`; JSONL configured by `extract_accessibility.SPECS_JSONL`, respecting `SPECMINE_SPECS_JSONL`. The local default ends in `specs.jsonl\specs.jsonl`. Round-1 CSVs are not modified.

```powershell
Set-Location -LiteralPath 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge'
python -B -m unittest test_m9_validation test_m9_review_context -v
python -B m9_review_context.py
```

**Procedure:** validate judgments and frozen fields using `read_labeled()`; require equality between negative keys and A–D groups; sort positives by key; randomly select for available-category coverage in the fixed order and fill up to 20, with seed 42. A multicategory line may cover several categories. All negatives are included. There is no subjective borderline selection or two-phase estimator. Positive individual probability remains empty; `review_selection_fraction` records only the 20/78 fraction. For negatives, inclusion is one within round-1 negatives, not in the corpus population.

**Context:** stream the complete JSONL to calculate SHA-256 and reject duplicate or missing selected specs. Check repository, path, tool, line number and text. Extract ±3 lines, including blank lines and respecting document boundaries. The heading parser uses an ATX/Setext ancestor stack, ignores fenced code blocks and separates the sampled heading from its parent. It is not a complete CommonMark parser: headings in lists, blockquotes and indented code are not interpreted as sections. Extraction does not automatically delimit a requirement block; record any manual expansion in `review_justification`.

**Outputs:** `data/m9_review_context.csv`, `.md` and `.json`. The CSV contains keys/location, text, detected categories, numbered context and bounds, parent heading/path, line heading, original judgment/categories/comment, group, selection reason, fraction and probability status. `revised_label`, `revised_categories`, `review_justification`, `reviewer`, `line_vs_block_decision`, `review_date` and `review_codebook_version` remain empty. The Portuguese Markdown is a reading copy; record review in the CSV. The manifest retains selection, seed, input hashes, content consulted per CSV item and CSV/Markdown output hashes. Its output hashes describe the initial package; later human edits must be archived separately. Existing files are protected against overwriting. Use a different `--output-prefix` to reproduce; `--positive-size`, `--window`, `--source`, `--jsonl` and `--groups` allow explicit inputs.

**Verified execution:** 22 negatives and 20 positives across 41 specs. Detected positive coverage (overlapping, not additive): compliance 9/20, visual 4/20, assistive_technology 11/20, general 8/20, interaction 7/20, semantic 6/20, motor_cognitive 2/20 and media 1/20. All 19 synthetic tests passed. Line consistency and overwrite protection tested; temporary-directory repetition produced SHA-256-identical CSV and Markdown. Both original labeled CSV hashes remain equal to provenance; review fields are empty. Manifest updated with final groups-document hash after checking identical reproduction, without human-field changes. These counts describe selection, not precision or judgment changes. No chart required.

**Human use:** review the line under codebook v1 separately from context/block interpretation. Original groups/labels are visible, so judgment is not blinded. Do not recalculate precision by replacing only 42 items; review all 100 or specify appropriate probabilities and estimator. Recall evaluation remains separate and conditional. No new labels or 9.4 authorization.

### Review-draft application and provenance audit

Inline Python was executed without a persistent helper script. Reading preserved strings and empty cells. All 42 keys were checked before writing; only seven review columns were filled, initially `reviewer=ai-draft`. The researcher later changed identification to `Andrew`. `review_codebook_version=1.0` and `review_date=2026-11-14` record local application date, not a claimed original evaluation date. There is one identified, nonindependent reviewer; no second agent evaluation or applicable intercoder kappa.

Before writing, initial CSV/Markdown/JSON package copied to `data/m9_review_before_draft`. Initial manifest remains frozen: compare its CSV hash with the archived CSV, not the now-filled one. `data/m9_review_draft_provenance.json` records before/after hashes, origin and summary. Markdown remains the initial reading copy without revised labels; CSV is the completed artifact. No AI indication was removed or round-1 labeled CSV changed.

Supplied-field counts: one `0→1` flip, zero `1→0`, 11 `block` items total; ten original negatives and one original positive. Nine is exclusively the count of negatives retained as `0` with `block`. Totals were checked, not adjusted to match the requested summary. Interpretation and limits are in the M9 analysis of `reasoning.md`.

Authorship inspection found initially empty review fields and no explicit AI mark in `m9_vocab_sample.csv` or `m9_recall_sample.csv` comments. Textual inspection is not an authorship detector and does not prove absence of AI assistance. Original provenance declares researcher-supplied judgments without second evaluation. `Andrew` identification is explicit, and initial `ai-draft` origin remains in history. Later reconciliation updated `after_csv_sha256` to current CSV, preserved the previous hash in `history`, and recorded `review_design=single reviewer, not independent`, one reviewer and kappa not applicable. No round-1 judgment or CSV was changed by reconciliation.

### V2 definition: draft status and freezing gates

Created English `docs/m9_v2_definition.md`, version **2.0-draft, not frozen**. It is the source for proposed block-boundary and disambiguation rules; motivation and analytical caveats are in the M9 analysis of `reasoning.md`. At this stage there is no new sample, implemented segmenter, regex change or v2 performance measurement.

The document separates coding/sampling block from task-attributed reference and requires structural grammar and task attribution to be resolved before definition approval. Implementation/testing on development material, parser/detector freezing and a separate sampling plan must then precede new block selection/labeling. The 300 development lines and contexts will not be reused as independent validation. This record follows v1 results, without retrospective preregistration.

Validation of this delivery: check current contextual CSV hash against corrected provenance and previous hash in history; check both original labeled CSV hashes; verify machine-field identity between initial and completed packages; run `python -B -m unittest test_m9_validation test_m9_review_context -v` and `git diff --check`. No v2 sampling command at this stage because sampling design does not yet exist. No chart required. No commit/push is created automatically by this documentation.

### V2 segmentation implemented in development (2.0-draft.1)

This stage follows the record above, which described preimplementation status. Created `m9_block_segmentation.py` and `test_m9_block_segmentation.py`; executable grammar and limitations are in `docs/m9_v2_definition.md`. Extractor v1 was not changed and no block accessibility classifier implemented.

In PowerShell, from the repository's absolute root:

```powershell
Set-Location -LiteralPath 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge'
python -B -m unittest test_m9_block_segmentation test_m9_validation test_m9_review_context -q
python -B 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m9_block_segmentation.py' --validate
git diff --check
```

The command uses `SPECS_JSONL` configured in the existing extractor and `data/m9_review_context.csv` only to select 41 development specs and check metadata, content and lines. The entire source is scanned for hashing and duplicate selected-spec detection; no random selection. `--source`, `--selection` and `--output-prefix` accept explicit paths. Writing refuses overwriting any component: repeat with another absolute prefix, without deleting the prior package. Integrity failures return nonzero; unsupported-structure diagnostics are preserved in JSONL, not treated as approved semantic coverage.

Artifacts actually generated: `data/m9_blocks_development.jsonl` (partitions, exact bodies, context, diagnostics) and `data/m9_blocks_development.json` (hashes, parser/script version, counts, 42-item mapping). Final execution checked 8.657 lines/41 specs, 2.766 primary records, 88 diagnostics; 37 tests passed. First attempt wrote no artifacts and identified the obsidian table with a blank line after its header; generic extension added with test and diagnostic before final execution. This history is development, not independent validation.

Added inspection table `docs/m9_blocks_development.md`: L449 is `[449,449]`, with header as context, excluding L451/L452. No precision/recall chart; a boundary table suffices for review at this stage. V2 remains **draft, not frozen**, without new sample, re-estimation or 9.4 authorization. Grammar/limitation review, task attribution, contextual classifier and prospective sampling plan remain. No commit/push.

## Key findings

The OpenSpec census has 34,227 absent references among 332,168 completed references with an anchor (10.3%, including 119 ambiguous states in the denominator); another 8,746 completed references have no anchor. Active and archived rates are 17.7% and 9.0%. The path taxonomy places 31,125 absent references (approximately 91%) in relative-path-with-extension or bare-filename-with-extension categories; this is syntax, not verified existence or resolver validity. The short-paper draft in `docs/short_paper_results.md` distinguishes this census from the preliminary history sample and multi-tool lexical counts.

The history procedure assigned 707/1,298 references to `never`, 383 to `deleted_before_anchor`, 120 to `created_later`, 53 to `renamed`, and 35 to `other`. These unweighted counts cover relative paths in 137 sampled repositories, not all missing references. They are not proof of implementation status; star bands describe popularity. Accessibility comparisons are exploratory and do not answer the task-level hypothesis.

## Open questions

It is still unclear whether accessibility requirements are concentrated in UI frameworks or spread across domains.

- Validate the task-level accessibility exposure and reference bridge before the M9 comparison.
- Audit history classification, Git failures, date-versus-ancestry rules and nonresponse; extend resolution to bare filenames.
- Reconstruct star-band/language inclusion probabilities before population estimation. Study lifecycle and popularity jointly without assuming causality.

## Short paper and M9 protocol — execution recorded on 2026-11-15

### Updated selection: two figures

Verification of this update passed 39 unit tests, 189 chart checks and the headless dashboard test (10 tabs, 14 tables, 15 alt texts), with only the expected Streamlit warning. Visual inspection identified and corrected the inherited “never committed” legend to “no addition detected” in this figure and shortened the vertical axis. No data/classification change or commit/push.

The short paper uses `data/chart_paper_gap.png` (Figure 1, census) and `data/chart_by_bucket.png` (Figure 2, descriptive/preliminary sample). The second was reused without a new figure, classification or sample. Regenerate only that image with `python -B chart_by_bucket.py`; check with `python -B check_charts.py`, `python -B test_app.py` and `git diff --check`. Input remains `data/classification_results.csv`. Title, subtitle, note, docstring and alt text adjusted to procedure categories and popularity; correct label threshold is ≥8%. The previous 100+ “census” note was removed: complete frame selection does not eliminate nonresponse. Historical maturity/non-implementation passages do not represent current interpretation.

`docs/m9_analysis_plan.md` and `docs/short_paper_results.md` separate future task-level decisions from historical reference-level results. The compact figure uses only `openspec_code_refs.parquet`, in the directory resolved by `db.SPECMINE_DATA`; no cloning or new lexical extraction required.

Run at the project root (`C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`):

```powershell
python -B chart_paper_gap.py
python -B -m unittest test_chart_paper_gap test_m9_block_segmentation test_m9_validation test_m9_review_context -q
python -B check_charts.py
python -B test_app.py
git diff --check
```

Outputs: `data/chart_paper_gap.png` and `data/chart_paper_gap.csv` (audit by role, total, absent, ambiguous and rate). Numbers calculated from Parquet; denominator includes ambiguous states, total includes residual and figure excludes refs without anchors. Alt text in `data/chart_alttext.json`, dependency in `chart_utils.py`, generation in `Makefile`; Discovery gallery displays the figure without adding a table to the existing 14. Separate CSV supports the paper figure numerically.

Local audit reproduced 34.227/332.168; 9.062/51.174; 25.159/280.869; residual 6/125; 119 ambiguous and 8.746 without anchors. Also reproduced M8 results and historical comparison p=0,169212, without executing M9 association. Do not run `make charts` just for this delivery: that target also includes extraction and cloning. No original validation artifact replaced.

Verification on 2026-11-15: figure and CSV generated; 39 unit tests passed; `check_charts.py` passed 189 checks with 15 PNGs/scripts/alt-text entries; `test_app.py` passed (10 tabs, 14 figures with tables plus the additional gallery figure, 15 alt texts). Only expected headless Streamlit-context warning. `git diff --check` passed. Visual inspection confirmed readable labels/counts and the note on ambiguities, residual and exclusions. Both documents reread; no M9 association, label changes or commit/push.

## Cross-cutting audit: image-only regeneration

Final verification on 15/11/2026: nine images regenerated directly (M0, M1, taxonomy, accessibility, M7, global composition, band composition and both bridges), without extraction/cloning. Passed 39 unit tests, 189 chart checks and headless dashboard; script AST and all 15 embedded alt texts checked. M9 summary executed with 15 figures present. Affected images visually inspected; `git diff --check` passed. No difference in extractor v1, M8 classification, frame/sample or original label CSVs. Historical records preserved and marked, not used as current conclusions. No commit/push or M9 association.

Editorial corrections require no extraction or cloning. Run chart scripts directly with fixed CSVs/Parquet; do not use make charts for this purpose. All generation scripts and docs documents were reviewed; interpretations corrected for taxonomy, lexical indicator, path calibration, historical categories and exploratory bridges. Shared-style never labels also changed. Judgment history remains intact, and explicitly marked old records are not current conclusions.
