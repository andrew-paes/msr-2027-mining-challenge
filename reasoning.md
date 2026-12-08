# Line of reasoning

## Repository scope and scientific limitations — 2026-11-21

The paper and its editing and compilation files are not part of this repository and are not required to reproduce the analyses.

- RQ1 uses references, not tasks, as its unit; reference absence does not prove missing implementation or functional incorrectness. Ambiguities remain in the historical denominator.
- RQ2 describes procedure-assigned categories, with observed unweighted counts and percentages. The initial automated run on three repositories preceded the expanded classification; the later seven-case human pilot developed the instrument, without independent validation or retrospective reclassification.
- `other` does not exclusively mean an inaccessible anchor. Git failures must not be confused with evidence of an empty search; timestamps do not establish ancestry. Renames are not a validated lower bound.
- Repository losses by popularity band were 6/50, 4/45 and 5/57; clone failure does not prove deletion or privatization. The task-level accessibility bridge is future development of this study, not a result attributed to the SpecMine authors.

Historical results and labels remain preserved, without recalculation.

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**Frozen RQs — version 1.0 (2026-11-15). Source: `docs/research_questions.json`.**

**RQ1 — primary, reference-level census**

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2 — secondary, descriptive/preliminary**

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Accessibility/M9 is outside the short paper's RQs. Historical categories do not establish implementation failure; popularity is not maturity.
<!-- END FROZEN RESEARCH QUESTIONS -->

## Current short-paper decisions — 2026-11-15

This record corrects the interpretation of the historical summaries below without changing their numerical results or original labels. Agreed title: **Done but Missing: Measuring the Reference-to-Code Gap in OpenSpec**. We do not claim absolute novelty, causal attribution to AI or proven implementation failure.

- **RQ1 (primary, census):** frequency of completed-task references absent at the anchor and variation by lifecycle. These are 34.227/332.168 **references**, not tasks; the historical denominator retains 119 ambiguities and excludes 8.746 references without anchors. Active: 9.062/51.174; archived: 25.159/280.869; residual: 6/125.
- **Form is not existence:** 17.799 relative paths with extensions and 13.326 bare names with extensions total approximately 91% of missing references. This does not validate real files, semantics or resolution; the other 9% is not necessarily noise.
- **RQ2 (secondary, descriptive/preliminary):** retain M8 procedure-assigned categories, scoped to `relative_ext`, 1.298 references/137 repositories out of 152 selected. The 84% is the sum of `never` and `deleted_before_anchor`, not proof of non-implementation. `never` means no addition detected for the path in recovered history. Git failures indistinguishable from empty output and temporal comparison without ancestry limit classification; we do not reclassify or validate the algorithm in this delivery.
- **Popularity, not maturity:** 0–9, 10–99 and 100+ star bands. `never` is 40,9%, 56,4% and 58,8%; in 0–9, `deleted_before_anchor` is 46,2%. Do not use “0 stars,” “serious repos” or a causal churn/non-implementation inversion.
- **Accessibility:** remains exploratory, not an answered RQ. The 60,4%/41,5% are reference-level proportions with repository-level exposure; medians/test are repository-level. The 97.883 candidates and 27,1% lexical indicator span multiple tools and are not human-confirmed requirements. OpenSpec round 1 retains weighted precision 54%, decision **rethink**, without validating task/repo-level exposure or other tools.
- **Future M9:** task unit, Y=1 if ≥1 eligible reference is absent at the anchor, unknown ≠ negative. The bridge, final exposure and clustered plan still require implementation/validation. Do not execute 9.4, introduce `statsmodels` or require GEE. `docs/m9_analysis_plan.md` records decisions now, not retrospective preregistration; complete and commit before 9.4.
- **Editorial delivery (selection updated on 2026-11-15):** `docs/short_paper_results.md` uses two existing figures: `chart_paper_gap.png` for RQ1 (census with counts/denominators, no p-values or sampling intervals) and `chart_by_bucket.png` for RQ2 (preliminary categories, observed unweighted proportions by popularity). This decision supersedes the earlier single-figure selection. Accessibility results are outside the short paper; `chart_outcomes.png`, `chart_bridge.png`, `chart_bridge_repo.png` and `chart_census.png` remain in the project, outside the short paper. Do not call 100+ an observed census: all frame repositories were selected, but failures occurred. Limitations/future work include other tools, inclusion by stars × language, nonresponse from 15 repositories and `bare_ext`. Do not infer failure causes without logs.

Older passages saying “tasks” for the census denominator, “real files,” “genuinely never implemented,” maturity or non-implementation must be read as historical formulations **superseded by the decisions above**, not current conclusions. The short-paper draft contains corrected wording; the recipe and checks are in `reproduction-steps.md`. No commit/push performed in this delivery.

> **Current narrative arc.** The traceability study uses SpecMine/OpenSpec. The census counts references, not tasks: 34.227/332.168 absent at the anchor (10,3%), with 119 ambiguities in the denominator and 8.746 without anchors excluded. Active: 17,7%; archived: 9,0%, but 73,5% of cases are archived. Approximately 91% have relative/name-with-extension forms, without existence validation. M8 describes assigned categories in 1.298 references from 137 repos: 84% is the sum of never/deleted, not proven implementation status. Popularity is not maturity. Accessibility remains exploratory, detector under review; task-level association not executed.

## Current pilot and human-evaluation status

Pilot closed as instrument development: P06/P07 adjudicated, P03 indeterminable and operational revision 1.2 frozen. Statements and corrections in `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`. **No new human audit in this delivery**, no main sample or commitment to 80 cases. RQ2 describes automated outputs, not validated performance; the pilot provides no precision, kappa or performance intervals. Participants declared AI only for later review, not original completion.

Accessibility/M9 is a separate historical/future line of work, not a short-paper results block. Current selection contains two figures and the global category table; M8 coverage is documented in a supporting table. Bibliographic reading and final layout remain pending.

## Initial M8 human-audit design — historical/superseded

**The prospective plans in this section were superseded by the decision above.** Preserved to trace pilot preparation, not to instruct a new evaluation.

**Record: 2026-11-15. Status: pilot prepared; human judgments still pending in this record.**

Historical M8 classification needs auditing because its labels depend on path resolution, recovered Git history and classification rules. An automatically assigned category does not by itself prove the file trajectory or absence of implementation. The audit will separately examine path interpretation, its state in the anchor tree and historical evidence; checking these aspects in the M8 sample does not automatically validate the entire reference census.

Andrew and Letícia will initially evaluate the same cases **independently**, without consulting the automated label or each other's judgment. Evaluating together from the start would produce a collective decision but would not distinguish initial agreement from discussion influence. Separation does not test reviewer competence: it preserves their interpretations and identifies rule ambiguities and evidence gaps. The automated label is hidden to avoid becoming the expected answer. Prior knowledge of a case must be recorded because blinding cannot be guaranteed retrospectively.

The workflow will be **individual judgment → response preservation → comparison → disagreement discussion → justified decision or indeterminable**. Original responses will not be overwritten by consensus. Disagreement does not automatically mean reviewer error, and agreement does not prove validity: both may share an incorrect interpretation. Insufficient evidence will remain unknown, without category imputation or artificial consensus.

The **seven-case pilot is training**, with purposive selection for diversity, not a probabilistic validation sample. It serves to improve the codebook, evidence presentation and effort estimate before the main sample. Its cases will be excluded from that sample and will not estimate validation precision, kappa or performance intervals. The candidate protocol specifies criteria that may differ from historical script rules; these differences must be distinguished from execution failures when interpreting the audit.

Judgments must be human, not AI answers merely signed by reviewers. Case-specific assistance, if any, must be recorded with limitations to assess its impact. Automated dossier preparation is not human evaluation or a gold standard. This audit does not establish functional implementation, does not evaluate accessibility/M9 and **does not change the frozen RQs**.

The operational procedure, response fields and individual instructions are in `docs/m8_audit_pilot.md`. Distribute only individual packages from `data/m8_audit_pilot_v2`, without the coordination folder. Comparison with automated labels, possible main-sample agreement and error synthesis will depend on completed judgments and the final protocol; they are not already obtained results.

## Exploratory history — do not use as current conclusions

The following sections preserve the historical sequence and interpretations. Older formulations about real files, implementation, maturity or answered accessibility questions are superseded by the current record at the beginning and the short-paper draft. Original quotations and labels were not rewritten to simulate earlier decisions.

## Historical accessibility question — outside the short paper's RQs

This hypothesis was preserved as exploratory history; it is not the paper's current question.

Among tasks marked complete, is the probability of pointing to code absent at the anchor commit different for accessibility tasks compared with other tasks?

H0: equal probabilities. H1: different probabilities (two-sided).

---

## Assumptions and vocabulary

> This section is the document's entry point. It explains, in language accessible to **non-developers** (project managers, product owners, people unfamiliar with GitHub), our vocabulary and the direction assumed from the investigation's start. Terms marked *(developed in M…)* are explored in depth only when the analysis gets there; here we give only short definitions.

### Assumptions

A clarification about the data source that applies throughout the study: most analyses use premined SpecMine artifacts, such as Parquet files. M6 also processes raw `specs.jsonl` text to identify accessibility requirements. M8 is the only stage that goes beyond supplied artifacts to clone repositories and reconstruct file classification through Git history.

A scope clarification that applies throughout the study: SpecMine is not a single tool. It gathers artifacts from **17 tools** for *spec-driven development* (plus Kiro in a separate census) and four “path buckets” without an identified tool. We selected **OpenSpec** (58,4% of specs) because it is the only format with completed-task marking checked against an anchor commit; the others have requirements, design and task documents but not that pair. This restricts the entire study to OpenSpec, leaving extension to the other 16 tools as future work.

The study direction came from initial data-model exploration: `openspec_code_refs` already contains `task_done`, `exists_at_anchor`, `anchor_sha` and `resolved_path`, precisely the columns needed to ask “does a task marked done have code at the commit?” This makes traceability (Q1) directly answerable from dataset fields without statistical inference (M2).

`reproduction-steps.md` is the *how*: the step-by-step recipe (M0–M8) for reproducing each result. Each M# here corresponds to the same M# there.

### Vocabulary (for non-developers)

- **accessibility**: requirements a spec states to make software usable by people with disabilities (screen readers, contrast, keyboard navigation). In the study, a “repository with accessibility requirements” is one whose specs mention these requirements. *(developed in M6, revisited in M8)*
- **alternative_path (alternative path)**: an outcome where the same filename appears at another repository path (0 cases in the study). *(developed in M8)*
- **stratified sampling / stratum**: dividing the population into groups (strata) *before* random selection to ensure every group appears in the sample. In M8, strata combine star band and language. *(developed in M8)*
- **anchor / anchor commit** (`anchor_sha`): the specific commit (repository “snapshot”) against which SpecMine checked whether the referenced file existed. “Code absent at the anchor commit” = at that exact snapshot, the file is not there. When the anchor is `NULL`, there is no snapshot to check and “does it exist?” remains unanswered. *(developed in M3/M4)*
- **archived (archived change)**: a spec for an OpenSpec change *already completed* (under `changes/archive/`). Not “abandoned”: the “done but missing” gap is *smaller* here (9,0%). *(developed in M3)*
- **bare filename** (`bare_ext`): a `code_path` containing only name + extension (e.g. `foo.ts`), without a directory. It is a real file but does not say *where* it should be. *(developed in M5)*
- **two-sided (test)**: a statistical test considering differences “in both directions” (group A larger *or* smaller than B). Its opposite, “one-sided,” considers one direction only. *(developed in M8)*
- **branch**: a parallel development line within the same repository.
- **layer**: each dataset table/file represents a type of information (spec layer, pull-request layer, reference layer). “Layer” means “table of a particular data type.”
- **long tail / right-skewed**: a common software-data shape: a few huge items and many tiny ones, “pulling” the mean upward and skewing the distribution right instead of forming a symmetric (normal) curve. *(developed in M0)*
- **census**: examining the **entire population** (all cases) instead of a sample. M3 through M7 are census stages; M8 is the sample. *(developed in M3)*
- **change_proposal (active change)**: an OpenSpec change *still active* (under `changes/<nome>/`), whose tasks may be marked done in the document before the code has landed. This is where the gap concentrates (17,7%). *(developed in M3)*
- **clean path** (`relative_ext`): a `code_path` with directory + extension (e.g. `src/foo.ts`), pointing to an exact location that can be checked directly. *(developed in M5)*
- **clone (`git clone`)**: downloading a complete repository copy (with its full history) from GitHub to the local computer to reconstruct what happened to each file. *(developed in M8)*
- **code_path**: the `openspec_code_refs` column holding the code path a task *names* in `tasks.md` (the spec cites “this task is implemented in `src/foo.ts`”). It is the spec itself saying *where* code should be; it does not come from a commit. *(developed in M5)*
- **commit**: a saved code “snapshot” at a given moment; each change is recorded as a commit with a date and author.
- **done**: a task whose checkbox was marked done by the spec author (`task_done=1`). Note: “done” here means *marked complete in the spec*, and the entire study asks whether that marking corresponds to code that actually exists.
- **created_later (created later)**: an outcome where the referenced file appears only in a commit **after** the anchor: code arrived late (implementation “lag”), but arrived. *(developed in M8)*
- **dataset**: the collection of data (tables) provided by the challenge in Parquet format.
- **deleted_before_anchor (written-and-removed)**: an outcome where the referenced code file was created but deleted before the anchor commit. *(developed in M8)*
- **descriptive / inferential statistics**: *descriptive* statistics summarize observations (means, percentages, medians) without asserting causes; *inferential* statistics try to generalize from sample to population and require a test with a null hypothesis and p-value. M8 describes medians (descriptive) and tests the hypothesis with Mann–Whitney U (inferential). *(developed in M8)*
- **stars / maturity**: a repository's GitHub star count (`repo_stars`), used as a *proxy* for “maturity”: more stars ≈ established/serious repo; few or none ≈ experiment/abandoned. Stars measure popularity, not engineering maturity; this is a convention, not a direct measure. *(developed in M8)*
- **exists_at_anchor**: an `openspec_code_refs` column stating whether the code pointed to by the task *exists* at the reference commit (`1` present · `0` absent · `2` ambiguous · `NULL` missing anchor). *(developed in M3)*
- **force-push**: forcibly rewriting Git history, deleting or changing old commits; it may make an anchor disappear from the clone. *(developed in M8)*
- **Git**: the version-control system storing each repository's change history: every saved change becomes a “commit.”
- **null hypothesis (H0) / alternative hypothesis (H1)**: the statistical-test convention: H0 is the skeptical position (“no difference between groups”) and H1 is “there is a difference.” The test seeks evidence *against* H0; if insufficient, we “do not reject H0.” *(developed in M8)*
- **is_merged**: a `pull_requests` column indicating whether the PR was *merged* (accepted and incorporated into code). In the dataset all 5.992 PRs have `is_merged=1`, so rejected ones are invisible. *(developed in M2)*
- **living**: the *current* OpenSpec spec (`specs/<capabilidade>/`). It has no `tasks.md`, hence generates no “done but missing” refs. *(developed in M3)*
- **Mann–Whitney U**: a statistical test comparing two groups (e.g. repositories with vs. without accessibility) without requiring normally distributed data. It asks whether the groups' rates appear to come from the same population. *(developed in M8)*
- **mean / median / skew**: three distribution summaries. **Mean** = sum divided by total (the “usual” average, sensitive to huge values). **Median** = the middle value (half above, half below; immune to giants, describes the typical case). **Skew** = how much a distribution leans to one side (0 = symmetric; beyond ±1 = already strongly asymmetric). *(developed in M0)*
- **never**: an outcome where the referenced code file was never created in repository history, on any branch. *(developed in M8)*
- **non_file (non-file)**: a `code_path` not pointing to a single verifiable file: a wildcard search pattern (“glob,” e.g. `src/*.ts`), an absolute path or a name without extension. Counts as “noise” in the taxonomy. *(developed in M5)*
- **OpenSpec**: the specification system (“workflow”) mined by SpecMine: specs live in `changes/` (active proposals), `changes/archive/` (completed) and `specs/` (current).
- **other**: an outcome outside the other categories: anchor missing from the clone (due to force-push) or an ambiguous situation. *(developed in M8)*
- **lifecycle role** (`spec_role`): each spec's category according to its OpenSpec workflow phase: archived change, active change or living. *(developed in M3)*
- **Parquet**: a compressed columnar file format for storing dataset tables.
- **pull request (PR)**: a proposed code change reviewed before acceptance (“merging”) into the repository.
- **p-value**: the probability of observing a difference as large as (or larger than) the one found **if the null hypothesis were true**. Low p (below the significance level) = evidence against H0; high p (such as M8's 0,169) = insufficient evidence. *(developed in M8)*
- **ref (reference)**: the link from a spec task to the code file intended to implement it. “Counting refs” = counting these spec→code links. This is the study's central counting unit.
- **renamed**: an outcome where the referenced file exists under another name (Git tracks the rename). *(developed in M8)*
- **repository (repo)**: a GitHub project's folder with all its code and history.
- **path noise**: a “false absence”: code exists but the file path was written strangely/invalidly. “Not path noise” = actual absence, not a malformed path. *(developed in M5)*
- **sample**: a small slice of the full dataset, used for quick exploration before examining everything. It is not the entire data; it is a subset.
- **significance (level)**: the agreed threshold (usually 5%, i.e. p < 0,05) below which evidence is considered strong enough to reject the null hypothesis. *(developed in M8)*
- **spec (specification)**: a natural-language document (Markdown) describing what software *must do*. It is the “request” written before code. In SpecMine, each spec may contain a task list (`tasks.md`) with checkboxes.
- **task**: a work item described in a spec, listed in `tasks.md` with a checkbox. The study counts these tasks and asks whether completed ones correspond to real code.
- **task_done**: an `openspec_code_refs` column marking whether each task was *completed* in `tasks.md` (`task_done=1` = marked done). It is the criterion behind “done.”
- **“missing” rate**: the proportion `exists_at_anchor=0 ÷ total completed refs with an anchor`. This is the M3 measure (10,3%) and **not** the same as the “never” rate (a subclassification performed later in M8). *(developed in M3)*
- **“never” rate**: the proportion `never ÷ total refs`. “Never rate 54,5%” = out of every 100 “done but missing” refs, ~54 point to code never written.
- **verifiable**: an accessibility requirement that can be checked objectively: it has a mandatory verb (“deve”/“shall”/“must”) or a measurable threshold (a number, ratio, AA/AAA web-accessibility level). *(developed in M6)*

> A **technical glossary** (formal definitions of fields such as `done but missing`, `exists_at_anchor`, etc.) is at the end of this document.

### Where do we start?

Before inferring anything, we need to describe the data's *shape*: what it looks like. The opening question is not “what is the answer?” but “what is the raw material we will work with like?” That material is SpecMine's **OpenSpec** subset (58,4% of specs), the only one of the 17 tools with completed-task marking. We chose one measure: each spec's length in lines (`n_lines`). Why this one?

First, size is the most *primitive* measure available. Every spec has a length independent of our decisions; no parsing or interpretation is needed. Any other information (topics, code blocks, keywords) is a *derived feature* already carrying a researcher hypothesis about what matters. `n_lines` is the neutral starting point.

Second, it is free: the column is already precomputed in the dataset, making it the cheapest choice; cheap is a virtue here because it avoids processing error.

Third, and most importantly, size is the *canary in the mine*. In software corpora, size distributions (code lines, file size, spec size) are famously long-tailed: a few huge items and many tiny ones. To characterize whether this corpus is approximately symmetric or long-tailed, `n_lines` is a simple starting point. This helps understand the analyzed variable but does not automatically determine statistical procedures for other stages. Each method depends on the variable, analysis unit, sampling design and procedure-specific assumptions.

There is also a link to later work: subsequent analysis compares *counts* (accessibility requirements per repository, references per repository), which also have long tails. `n_lines` is effectively a size count, an honest representative of that family of variables.

An important qualification: `n_lines` is not the variable of the study's central hypothesis (which concerns the missing-code *rate*, a proportion). It was selected as the *canonical representative of a quantitative count variable*: it tells us immediately “this corpus is strongly right-skewed and long-tailed, so do not assume normality.” This is a *sanity-check* question, not a hypothesis question.

Why not something else? Any derived feature would require parsing and embed a decision; a categorical variable (such as `archived`) cannot measure distribution *shape*, because skew and Shapiro–Wilk apply only to quantitative variables. M0 therefore uses only `n_lines` for *shape*. The categorical side (corpus *composition*, via `spec_role`) enters later in M3, where it intersects with the study phenomenon.

---


## M0: Sample stats (SpecMine)

1. **Question:** what is the SpecMine sample data like?
2. **Source data:** SpecMine sample (v1.1): `spec_content_features.n_lines` and `spec_files.spec_tool` (tool composition).
3. **Code/criterion:** `m0_sample_stats.py`: mean/median/skew (full sample) + Shapiro–Wilk (subsample of 5.000, test limit). The chart comes from `chart_m0.py`, which caps at the 99th percentile **for visualization only**; statistics reported here come from `m0_sample_stats.py`, on **uncapped** data.
4. **Result:** `n_lines` mean 90,8, median 56, skew 11,4, Shapiro p≈0. Composition by `spec_tool`: `openspec` 77,4% (22.132 of 28.583 specs), `speckit` 6,5%, `docs_embedded` 5,2%, `specweave` 3,4%, `moai` 2,3%, `specs_generic` 1,7%; the other 15 categories are each below 1%.
5. **Analysis and interpretation:** Before data shape, a composition note applying throughout the study: the sample is **77,4% OpenSpec**, intentionally. Among SpecMine's 17 tools, OpenSpec alone has completed-task marking (`task_done`) checked against an anchor commit (`anchor_sha`/`exists_at_anchor`); the others have requirements, design and task documents but not that pair. That is why the entire study relies on OpenSpec specs. Returning to shape, we start with the cheapest signal: comparing **mean and median together**. In a normal distribution, which is symmetric and unimodal, mean, median and mode coincide. Here the mean–median difference is an initial asymmetry signal, later complemented by skew and Shapiro–Wilk. The `n_lines` mean (90,8) greatly exceeds its median (56,0): a few *giant* specs pull the mean upward, while the median stays near the typical value. We report both intentionally: the **median describes the typical value**, and the **mean reveals the giants' influence**. Showing both exposes their different sensitivity to extremes. To **quantify** the tilt, we calculate **skew**, measuring asymmetry. The rule of thumb is skew ≈ 0 for symmetry; beyond ±1 is already strongly asymmetric. The observed **11,4** is extreme, confirming a long right tail. The formal **Shapiro–Wilk** test then tests “the data come from a normal distribution.” Its p-value, reported near zero due to rounding, is very strong evidence against normality; it does not mean H0 has approximately zero probability of being true. With 5.000 observations, Shapiro–Wilk can detect small departures, so interpretation jointly considers histogram, skew and descriptive statistics. We do not *prove* nonnormality; we **reject normality**. Shapiro–Wilk has low power in small samples, but this corpus has 28.583 specs and the test uses a 5.000-observation subsample. The analysis uses the same 5.000-observation subsample for Shapiro–Wilk and skew to maintain indicator consistency. This is not a rigid `scipy.stats.shapiro` function limit: SciPy warns that above this size the p-value may be inaccurate although W remains accurate. The large subsample supports stability, and `random_state=0` fixes the seed so **rerunning produces exactly the same result**. We organize this as an **evidence ladder**: *mean vs. median* (asymmetry signal?) → *skew* (how strong?) → *Shapiro–Wilk* (formally reject normality?). Three complementary diagnostics converge: (1) mean ≫ median, suggesting a long right tail; (2) skew = 11,4, extreme asymmetry; (3) Shapiro–Wilk p ≈ 0, formal normality rejection. No single measure would suffice, but their convergence makes the conclusion robust: **strongly right-skewed, long-tailed data**. Most specs are short (median 56 lines), but a few have *thousands* of lines, creating a long, thick right tail. There is **very strong evidence that `n_lines` is not normal and is strongly right-skewed**. The chart needs a caution: the histogram caps at the 99th percentile (`n_lines.clip(upper=552)`), otherwise the 286 longest specs would compress the distribution body and all 60 bins would look near zero. This creates an isolated end bar resembling a second peak near 550 lines. It is not a real cluster around 550: the top 1% (286 specs, from 552 to the maximum 6.610 lines) was capped at 552 and placed in the final bin, which contains 298 specs (286 capped plus 12 naturally there), versus 8 to 13 in neighboring bins, roughly a 30× jump. Without capping, those 286 values would span 552 to 6.610 in a thin tail and the peak would disappear. The bar is the visual signature of giants pulling the mean to 90,8 while the median stays 56, not a second mode. The practical consequence is more modest than “abandon parametric tests.” First, the study fits no linear regressions, so assumptions such as linearity, homoscedasticity and residual independence are not requirements of the procedures executed. Shapiro–Wilk in M0 diagnoses `n_lines` normality; Mann–Whitney U in M8 explores repository-rate differences. Second, central results are **censuses**, not sample estimates: M3's 10,3% covers *all* 332.168 refs and M5's taxonomy *all* 34.227; there is no sampling uncertainty for a significance test to resolve. Where sampling occurs, M8 reports descriptive sample proportions and an exploratory repository-level inferential check. That check lacks design weights and does not itself establish a population relationship. “Parametric or nonparametric?” is **not decided here**: M0 is essentially **descriptive**. M8's Mann–Whitney U was selected for its variable, unit and sampling design, not the distribution of `n_lines`. Shapiro–Wilk remains a specific diagnostic normality test. M0's value is therefore **descriptive**: knowing `n_lines` is asymmetric guides *summary and presentation*: use the median as typical, report the mean with the tail caveat, and never equate the mean with “the typical value.”
6. **Decision + alternatives:** do not establish a universal statistical rule from the `n_lines` distribution. Each procedure must consider its variable, analysis unit, sampling design and method assumptions.
7. **Meaning:** data are *strongly right-skewed and long-tailed*; this provides context and justifies statistical choices throughout the analysis.
8. **Link:** showed that we needed to choose **one** specific question and check sample representativeness (M1).

---

## M1: Sample vs Full: is the sample representative?

1. **Question:** does the sample differ greatly from the full dataset?
2. **Data:** SpecMine sample (v1.1) vs full (v1.0): `spec_files`, `openspec_code_refs`, `spec_links`, `pull_requests`, and `spec_content_features.n_lines` (OpenSpec-only skew).
3. **Code/criterion:** `m1_sample_full.py`: row counts per table; composition by `spec_tool`; mean/median/skew + Shapiro–Wilk for OpenSpec-only `n_lines`.
4. **Result:** sample 28.583 specs = 6,1% of 470.795; refs 7,0%; PR layer 5.335 (89% of 5.992); composition also differs: 51,5% `archived` in sample vs 33,3% in full. Full composition by `spec_tool`: `openspec` 58,4% (274.955 of 470.795), `speckit` 11,6%, `adhoc_other` 8,2%, `specs_generic` 6,7%, `docs_embedded` 4,1%, `root_bare` 3,7%, `caffeine` 3,0%, `conductor` 1,6%, others <0,5% each. Sample OpenSpec rises to 77,4% (overrepresented). OpenSpec-only (`n_lines`, n = 273.953): mean 77,8, median 52,0, skew 15,4, Shapiro p≈0.
5. **Analysis and interpretation:** The question sounds simple (“is the sample like the full data?”), but determines the validity of everything afterward. Before trusting sample numbers, we needed to know whether it was a *miniature portrait* (like a good random sample) or a *biased subset* (like handpicked photos). The cheapest check compares simple counts: specs, refs, PRs. If representative, all would fall by the **same** proportion; they do not, and the *difference between proportions* tells the story. The raw size is not alarming: 28.583 specs is **6,1%** of 470.795, and a 6% slice *can* be representative if randomly drawn. The problem is internal composition: PRs retain 5.335 records (**89%** of 5.992), almost complete while specs are sparse. This discrepancy signals *nonrandom* sampling: nearly all of one layer but only a fraction of another; the sample is not a microcosm. The decisive `spec_role` finding is **33,3%** `archived` in full vs **51,5%** in sample: archived specs are *overrepresented*. This matters because M3's “done but missing” rate is **not uniform**: 9,0% archived vs 17,7% active changes. Excess archived changes would *underestimate* the phenomenon, measuring in a subset tilted toward the *lower* gap. OpenSpec-only full `n_lines` skew is **15,4** (mean 77,8, median 52,0, Shapiro p≈0), more asymmetric than the overall sample (11,4), confirming M0's tail for the analyzed subset. The conclusion is an instruction: **move to full data**. M3's census needs the whole population, not a biased 6% slice. The sample served as a cheap exploration bench, but any headline about “how many completed tasks have no code” must use the full dataset.
6. **Decision + alternatives:** migrate to **full**: the sample is a star-curated slice too small for the census.
7. **Meaning:** the phenomenon must be measured on full data, not the sample.
8. **Link:** led to migration from sample to **full dataset** (M3).

---

## M2: The research pivot

1. **Question:** what actual question does the data support?
2. **Source data:** (not data; a decision) reading the challenge call + the two preprints.
3. **Code/criterion:** not applicable (a conceptual decision).
4. **Result:** **traceability (Q1)** becomes central; **accessibility (Q2)** secondary; **PR review (Q3)** downgraded to a threat; **trust** becomes motivation, never a causal conclusion.
5. **Analysis and interpretation:** M2 produces no number: it produces a **decision**, the study's costliest because it discards two entire questions. The starting asymmetry is that the three questions do not have equal *evidence weight*. Traceability (Q1) was almost *tailor-made* for SpecMine: `openspec_code_refs` already contains `task_done` and `exists_at_anchor`, the two required columns. Data answer Q1 **by construction**, without inference. PR review (Q3) has the opposite problem: it requires observing *rejection* (a PR a human examined and refused), precisely what the dataset omits. All 5.992 spec-touching PRs have `is_merged=1`: only accepted, merged ones are there. Rejected and closed ones, where distrust might appear, are **invisible**. This is classic survivorship bias: observing only what “survived” and concluding about what was discarded, like assessing a recipe only from dishes leaving the kitchen, never returned ones. Q3 is not uninteresting; it is **unanswerable** with these data, and any answer would be invented. The same caution applies to “trust.” It is tempting to conclude “reviewed specs generate greater trust in code,” but the dataset does not measure trust; it enters as **motivation**, never a causal conclusion. Accessibility (Q2) remains **secondary**: answerable through M6's verifiable-requirement counts but not SpecMine's core axis. Choosing Q1 is less a preference than a **fit**: it alone aligns question and data without excess or gaps.
6. **Decision + alternatives:** Q1 central because SpecMine was *designed* for it (`openspec_code_refs` already has `task_done` + `exists_at_anchor`); Q3 discarded because every dataset PR has `is_merged=1` (rejected/closed ones, where distrust might appear, are invisible).
7. **Meaning:** this decision shapes every subsequent step.
8. **Link:** defined the central question (Q1), measured on full data (M3).

## M3: Full census: the phenomenon exists at scale (and concentrates in active changes)

1. **Question:** how many are “done but missing,” and *where* does the gap concentrate?
2. **Data:** `openspec_code_refs` filtered by `task_done=1 AND anchor_sha IS NOT NULL`, columns `exists_at_anchor` and `artifact_path`.
3. **Code:** SQL via DuckDB + `classify_spec_role()` (derives lifecycle role from the `tasks.md` directory); chart `chart_census.png`.
4. **Result:** **N = 332.168** references from tasks marked complete **with** a resolved anchor commit (the **8.746** completed references **without** anchors are excluded and reported in M4); **34.227** have absent code (`exists_at_anchor=0`), an **overall rate of 10,3%** (297.822 present + 119 ambiguous complete the total). This decomposes into **group rates, each with its own denominator** (not percentages of the 10,3%): **17,7% in `change_proposal`** (9.062 of 51.174) and **9,0% in `archived`** (25.159 of 280.869). A residual 125 `non-openspec` refs has 6 absent = 4,8%; `living` and `na` have zero refs.

   | Group | Total (n) | Code absent | Absence rate | % of absent |
   |---|---|---:|---:|---:|
   | Total (completed with anchor) | 332.168 | 34.227 | 10,3% | 100% |
   | `change_proposal` (active change) | 51.174 | 9.062 | 17,7% | 26,5% |
   | `archived` (archived change) | 280.869 | 25.159 | 9,0% | 73,5% |
   | `non-openspec` (residual) | 125 | 6 | 4,8% | 0,0% |
   | `living` / `na` | 0 | 0 | - | - |

    *Total (332.168) = 34.227 absent (10,3%) + 297.822 present (89,7%) + 119 ambiguous (0,04%).*

5. **Analysis and interpretation:** M3 gives the first scale number (34.227 references, 10,3%), but alone it does not say *where* the gap lives. We needed `spec_role`, each spec's lifecycle role, which the dataset does not supply ready-made. Joining `spec_files` for the role **silently fails** because that table stores `spec.md`, never the referenced `tasks.md`. Role must be a **pure directory function** of `artifact_path` (`changes/archive/` = archived, `changes/<nome>/` = active, `specs/` = living). Deriving from where the file *lives* makes the finding possible. Intuition changes: “the gap is in retired specs and abandoned projects” is **not supported**; archived rate **9,0%** is *below* the 10,3% average. The gap is in **active changes**, **17,7%**, nearly twice archived. That is a *rate* reading; *composition* differs: `archived` is much larger (280.869 vs 51.174), so **73,5%** of the 34.227 absent references (25.159) are archived and **26,5%** (9.062) active. These readings complement rather than contradict each other. The explanation lies in OpenSpec workflow semantics. An **active change** (`change_proposal`) is a document preceding code: `tasks.md` is its task list, and ticking a box does **not** assert “code already exists and is committed”; it records an **intention**. The author (or AI agent with the author) checks tasks while *planning* the change, like crossing off proposed work. Thus `task_done=1` can coexist with `exists_at_anchor=0`: document “done” is an **intent declaration**, not **certification of code existence**. `living` has **zero** refs because `tasks.md` exists only under `openspec/changes/`, never `openspec/specs/`. The phenomenon is therefore a property of OpenSpec's **active-change workflow**, not living specs or “abandoned projects.” Two cautions: the “missing rate” (10,3% overall, 17,7%/9,0% by group) is **not** the “never rate”; it measures `exists_at_anchor=0`, not whether code was never written, removed or arrived later, which M8 separates. Also, “lag” is an *interpretation* not yet supported by M3: asserting code “will arrive” requires cloning the change_proposal subset and classifying each ref; it remains a hypothesis. The more modest census finding is that **role matters**, with a larger gap in active changes (17,7% vs 9,0%).
6. **Decision:** denominator = completed refs **with** `anchor_sha`; `NULL` anchors reported separately. `spec_role` is derived from path, not a join column, because `spec_files` stores only `spec.md`: the referenced `tasks.md` lives only under `openspec/changes/`, and role is a pure directory function.
7. **Meaning:** “completed without code” is not marginal but a large-scale phenomenon, and a property of OpenSpec's **active-change workflow**, not “abandoned projects” (smaller gap in archived changes, 9,0%, larger in active, 17,7%).
8. **Link:** before classifying, we needed to understand `exists_at_anchor` (M4).

---

## M4: Discovery: `exists_at_anchor` is not binary

1. **Question:** is the column really 0/1?
2. **Data:** `openspec_code_refs`, column `exists_at_anchor`.
3. **Code:** SQL `GROUP BY exists_at_anchor`.
4. **Result:** `0` (51.979), `1` (361.083), `2` (130, in 5 repos), `NULL` (22.209), and **`NULL` ⟺ `anchor_sha=NULL`** (perfect correlation). Of 22.209 null-anchor cases, **8.746 have `task_done=1`** (completed without anchors, excluded from M3). The **51.979** with `exists_at_anchor=0` count **all** refs without filtering `task_done`; M3's census (**34.227**) restricts to `task_done=1`. The difference of **17.752** is absent-code refs **not** marked complete.
5. **Analysis and interpretation:** M4 seems a formality (a simple `GROUP BY`), but is the guardrail supporting M3. The 10,3% calculation counts `exists_at_anchor=0` over completed refs with anchors and **assumes** a binary column. Trusting a headline without checking the column invites silent error, so we examined it without M3's filter. It has **four** values: `1` present (361.083), `0` absent (51.979), `2` ambiguous (130), `NULL` (22.209). Each tells a story. All 22.209 `NULL` cases **exactly coincide** with null `anchor_sha`: perfect correlation. `NULL` is not merely a poorly filled spreadsheet's missing data; it is **deterministic**: without a resolvable reference commit, existence **has no answer**, and `NULL` honestly records that. The 130 ambiguous refs occur in only 5 repos, one holding 100. M3's `anchor_sha IS NOT NULL` denominator **already excluded** all 22.209 `NULL`s, so its headline is safe, but only verified because we checked. Counting them absent would inflate the gap; mishandling them could distort the denominator. M4 is a **data-quality contribution**: `DATA_DICTIONARY` describes a binary column (“1 if it existed”), whereas actual `0/1/2/NULL`, with `NULL ⟺ anchor_sha NULL`, is a correction future SpecMine users inherit.
6. **Decision:** document as a **data-quality contribution**; treat `NULL` separately, not by addition.
7. **Meaning:** the column is underdocumented in `DATA_DICTIONARY`; without this discovery, any headline would be wrong.
8. **Link:** enabled safe measurement of 10,3% and progression to taxonomy.

---

## M5: Taxonomy: real file or path noise?

1. **Question:** of 34.227, how many are real files and how many noise?
2. **Data:** `openspec_code_refs`, M3 filter, column `code_path`.
3. **Code:** `taxonomy.py` → `classify_path()` by path *form*: `relative_ext` (directory + extension), `bare_ext` (name + extension), `non_file` (glob / absolute / no extension); chart `chart_taxonomy.png`.
4. **Result:** of 34.227 refs, `relative_ext` 17.799 · `bare_ext` 13.326 · `non_file` 3.102 → **91% real files (31.125 of 34.227), 9% noise**.
5. **Analysis and interpretation:** M5 addresses the natural objection: “what if the 34.227 missing items are malformed paths (noise), not actually missing files?” `code_path` comes from the path the spec itself **names**: a `tasks.md` task cites its intended implementation file, parsed from the task text (“code path named by a task” in `DATA_DICTIONARY`). It does **not** come from a commit or separate reference table; `anchor_sha` enters *later* to check tree existence (`exists_at_anchor`). Thus `code_path` is the **spec's claim** about where code should be; M5 judges real file versus noise. We classify by path **form** rather than intuition. Why **three levels, not two**? Binary file/non-file hides ambiguity. `src/foo.ts` identifies an **exact** location; `foo.ts` is clearly a real file but **does not say where**, preventing direct lookup. `non_file` includes `*.ts`, absolute paths or extensionless names that do not identify a file. Combining the first two would hide that `bare_ext` is intermediate: a real file but **unusable for verification**. The counts counter the noise objection: 17.799 `relative_ext` + 13.326 `bare_ext` = **31.125 (91%)** real files; only **3.102 (9%)** `non_file`. “Done but missing” is therefore **not** a malformed path but a file that should exist and does not. **Never add** 9% `non_file` to “real missing”: “cannot interpret the path” differs from “valid path, absent file,” and mixing contaminates rates. This tripartition determines the next step: only 17.799 localizable `relative_ext` form the clone/classify population because Git can resolve them to distinguish never written, written-and-removed and created later.
6. **Decision:** **3 levels**, not 2, because `bare_ext` is ambiguous about *where*, unlike directly searchable `relative_ext`. Guardrail: **never add** `non_file` to “real missing.”
7. **Meaning:** “done but missing” is **not** a malformed path: it is a file that should exist and does not.
8. **Link:** 17.799 `relative_ext` become the cloning + classification population.

---

## M6: Accessibility: what do specs request?

1. **Question:** which accessibility concerns appear, and what proportion are verifiable?
2. **Data:** `specs.jsonl` (470.795 specs, raw text) + `spec_content_features` (context).
3. **Code:** `extract_accessibility.py`: streaming + vocabulary (`WCAG`, `Section 508`, `ADA`, `a11y`, `screen reader`, `alt text`, `ARIA`, `keyboard`, `contrast ratio`, etc.) + **line-level verifiability** rule; chart `chart_accessibility.png`.
4. **Result:** **97.883** requirement lines in 10.717 repos; **27,1% of these lines are verifiable**; openspec 37,0% vs docs_embedded 8,9%.
5. **Analysis and interpretation:** M6 answers Q2, the secondary question retained by M2, but not by counting *how many* specs mention accessibility: we ask *how testable* their requests are. We stream the **entire** 470.795-spec `specs.jsonl` corpus **line by line**, searching the accessibility vocabulary in `ACCESSIBILITY_PATTERNS` in `extract_accessibility.py`: WCAG, Section 508, screen reader, alt text, ARIA, keyboard navigation, contrast, etc. Each matching line becomes an “accessibility requirement line”: **97.883** across 10.717 repos. We apply a **verifiable** criterion, a **reproducible rule, not taste**, implemented by `IMPERATIVE` (`shall`/`must`) and `THRESHOLD`: a line is verifiable if it contains `shall`/`must` **or** a measurable threshold (ratio such as 4,5:1, comparison followed by a number, WCAG AA/AAA level, or number with unit). The contrast is **verifiable** versus **vague**: “the app should be accessible” fails, whereas “contrast should be at least 4,5:1” can be measured. This applies **per line**, not per spec: one testable and ten vague lines would disappear in a document-level judgment. Overall **27,1%** of 97.883 lines are verifiable, so almost three quarters of accessibility requests are vague. Rates are **not uniform**: formal tools (`openspec` 37,0%, `speckit` 35,6%) yield **much more** verifiable requirements than embedded documentation (`docs_embedded` 8,9%). Formal tools impose templates and “shall/must” vocabulary and thresholds; README prose is free text where accessibility tends to be an intention rather than criterion. Guardrails: do not search `ADA` as a standalone acronym, which collides with Ada and Cardano; `caption`/`transcript` were removed for false positives. M6 prepares M8, where accessibility-requirement presence, often aspirational, is crossed with the “never implemented” rate.
6. **Decision:** verifiability is **per line** (`shall`/`must` or measurable threshold), not per spec; `ADA` case-sensitive (avoid Ada language and Cardano token); `caption`/`transcript` removed (false positives).
7. **Meaning:** formal tools (openspec, speckit) produce **much more verifiable** accessibility requirements.
8. **Link:** feeds the accessibility × implementation bridge (M8).

---

## M7: Calibration: how much is path normalization?

1. **Question:** how much “missing” could merely be a differently written path?
2. **Data:** `openspec_code_refs` with `exists_at_anchor=1` and populated `resolved_path`.
3. **Code:** comparison `resolved_path != code_path`.
4. **Result:** `relative_ext` resolves to a different path in **15,2%**; `bare_ext` in 94,8% (but this is **tautological**: resolving a bare name always adds a directory).
5. **Analysis and interpretation:** M7 is **calibration**, not a new count. “Missing” is M3's “done but missing”: `exists_at_anchor=0`, the task-named file **not found** at the reference commit. The objection is whether some absence is really code at a slightly different path: renamed file, moved directory or normalized path. We inspect refs that **succeeded** (`exists_at_anchor=1`) with populated `resolved_path`, the “matched tree path” recording the **actual** Git-tree location found (`DATA_DICTIONARY`). Missing cases have no `resolved_path` to compare. We measure how often it differs from written `code_path`. For `relative_ext`, the difference rate is **15,2%**: the file **was found**, but under a **different** path, a “fuzzy” path signature (renamed, moved or normalized), not absence. For `bare_ext`, **94,8%** is **tautological**, not informative: `foo.ts` has no directory, so resolution adds one (`src/foo.ts`), producing `resolved_path != code_path` almost by construction. Citing 94,8% as rename evidence would be an **interpretation error**, a signature of the artifact rather than phenomenon. **Only 15,2%** is used as a rename/normalization signal. This calibrates clone/classify: when M8 separates never/deleted/created_later/renamed, it needs rename detection (`git log --follow`) because ~15% of written paths differ from the actual location even when code exists.
6. **Decision:** use **15,2%** as a rename/normalization signal; **do not** cite 94,8% (an interpretation error).
7. **Meaning:** motivates the rename/temporal layer in cloning + classification.
8. **Link:** defines what cloning + classification needs to recover.

## M8: cloning + classification + bridge: how many are actually “never”?

1. **Question:** of “done but missing,” how many were *never implemented* (versus renamed or implemented later)?
2. **Data:** `taxonomy_e0.csv` (17.799 `relative_ext`) + `spec_files` (stars/language) + repository `git clone`.
3. **Code:** `clone_classify.py`: `classify_ref()` with six categories (five observed), `ALL_BRANCHES=True`, `git log --diff-filter=A` / `--follow`; charts `chart_outcomes.png` + `chart_by_bucket.png` + `chart_bridge.png` + `chart_bridge_repo.png`.
4. **Result:** (M8 sample: 137 successfully cloned repositories and 1.298 classified references) **never 54,5%** (**overall** repository median 66,7%) · deleted_before_anchor 29,5% · created_later 9,2% · renamed 4,1% · other 2,7% · alternative_path 0%. **Maturity inversion** (0–9: deleted 46% > never 41%; 10+: never ~57–59%). **Bridge (accessibility):** aggregate reference-level `never` proportion: 60,4% (with accessibility) vs 41,5% (without); repository median **within each accessibility group**: 70,7% vs 50,0%, complementary measures (aggregate proportion weights repositories with more references more heavily; median gives each repository equal weight), persisting across all buckets.
5. **Analysis and interpretation:** M8 answers what the dataset could not. M3's 10,3% and M5's 91% real files described *what*: tasks marked complete without anchor code. Parquet gives `exists_at_anchor=0`, **not why**. Distinguishing never written, written-and-removed, written later and renamed requires history: we attempted cloning all 152 sampled repositories, succeeded in 137 and classified 1.298 refs using `--diff-filter=A` / `--follow`. This is the **only** stage not reading Parquet. Choices are motivated: `ALL_BRANCHES=True` so “never” means *never on any branch* (conservative: an unmerged feature branch counts as implemented); local clone rather than API avoids rate limits and supports rename detection; sampling is stratified by repository. Strata combine star band (0–9, 10–99, 100+) and language. Band quotas (50, 45, 57; total 152) are intentionally disproportionate: all 57 in 100+, 45 of 147 in 10–99 (≈30,6%), 50 of 2.332 in 0–9 (≈2,1%). Within bands, largest-remainder allocation distributes quota proportionally across languages, ensuring exact totals. Within strata, repositories are randomly sampled without replacement (`DataFrame.sample`, `random_state=SEED`). A fixed seed makes the draw reproducible, not rule-based deterministic selection: it is pseudorandom. Before the numbers, a note on their source: global values (54,5% never, 29,5% deleted_before_anchor, 9,2% created_later) come from the **distribution printed by the script** (`m8_bridge.py` reads `classification_results.csv` and prints `value_counts()`), now also shown in **`chart_outcomes.png`**. The other two charts show subsets: `chart_by_bucket.png` shows composition **by bucket** (the inversion), and `chart_bridge.png` shows the accessibility **bridge**. Bucket percentages (such as 46% vs 41%) come from the same script's `crosstab`. The result has one primary and two secondary readings. The primary reading is **54,5% never + 29,5% deleted_before_anchor = 84% genuinely absent**: predominantly code that never existed or was removed, not measurement error. This closes M3's lag question: `created_later` is 9,2% of classified sample references, not the predominant explanation, but cannot be extrapolated without sampling design. “Maturity” is a **proxy**, `repo_stars` from `spec_files.parquet`, grouped in `clone_classify.py` as `0–9`, `10–99`, `100+`. Stars measure popularity, not engineering maturity; “serious repo versus experiment” is a convention, not a direct measure. The first secondary reading is **maturity inversion**: 0–9 stars has deleted (46%) above never (41%), *churn*; 10+ has never (~57–59%), *non-implementation*. The second is the **accessibility bridge**: 60,4% never with accessibility vs 41,5% without, persisting across star buckets. This is compatible with declared accessibility requirements not becoming implementation, but remains exploratory: repository-level comparison did not reject H0 (p = 0,169), and the test lacks sampling-design correction. The bridge is **not regression**: `pd.crosstab` + `.mean()` is descriptive comparison, without lines, residuals or coefficients. **Hypothesis and inferential check:** M6 motivates the hypothesis that repositories declaring accessibility requirements have a higher `never` proportion. H0: equal repository-rate distributions with/without accessibility; H1: different distributions. `chart_bridge_repo.png` shows medians 70,7% vs 50,0%, unlike reference aggregates 60,4% vs 41,5% because aggregates weight repositories with more references while medians weight each equally. The comparison uses repositories, not falsely independent nested refs. Two-sided Mann–Whitney U did not reject H0 at 5% (p = 0,169). Interpret cautiously: sampling was disproportionately stratified by stars and language, 15 selected repositories failed cloning, and the test incorporates no design correction. The observed difference is descriptive evidence of a possible association, not an established population relationship. Finally, `classification_results.csv` stores **classification**, not the SHAs that produced it: a decision not to enrich the artifact.
6. **Decision:** stratified sampling (stars × language), probabilistic and reproducible: fixed band quotas (50 / 45 / 57; 100+ as census), allocated to languages by largest remainder, random without-replacement selection within strata (`random_state=SEED`); `ALL_BRANCHES=True` (conservative); `git clone` instead of API (the only nondeterministic stage: Git is mutable); six categories, five observed; report **refs and repos** (nesting).
7. **Meaning:** 84% are classified `never` or `deleted_before_anchor`; observed composition varies descriptively across star buckets. The accessibility bridge shows descriptive differences but does not establish a statistically significant population relationship.
8. **Link:** this is the paper's central result.

**Three-level reading (M8).** Distinguish (1) **census measurement**: M3–M7 over the entire population (10,3% missing, 91% real files, 27,1% verifiable); (2) **sample observations**: M8's 137 repositories (54,5% never, medians 70,7% vs 50,0%); (3) **remaining hypothesis**: accessibility × non-implementation association, not established as a population relationship by Mann–Whitney U (p = 0,169). If population generalization is needed, do not simply add tests: incorporate star-band/language inclusion weights, especially larger selection fractions at 10–99 and 100+, and assess bias from 15 clone failures. Probabilistic selection gives known repository inclusion probabilities (approximately 2,1% in 0–9, 30,6% in 10–99 and 100% in 100+), enabling inverse-probability weighting.

---

## M9: prospective vocabulary validation, before traceability analysis

This stage prepares human validation on **spec** lines; it does not yet match ref→task or compare M9 outcomes. The execution protocol is in the same-named section of `reproduction-steps.md`; the English codebook is in `docs/accessibility_codebook.md`. Round-1 labels were supplied by the researcher without independent agent evaluation. Closed results and the review decision are recorded below.

**Rationale and construct separation.** The eight categories are a curated operationalization conceptually aligned with WCAG 2.2's four principles (Perceivable, Operable, Understandable, Robust), not an official taxonomy or complete standard coverage. Explicit mapping supports content validity but does not demonstrate precision or corpus coverage. Studies by Alshayban, Ahmed and Malek (ICSE 2020), Bi et al. (TOSEM 2022, *Accessibility in Software Practice: A Practitioner's Perspective*), Chen et al. (2022, arXiv:2203.06422) and Zhong et al. (*ScreenAudit*, 2025, arXiv:2504.02110) provide empirical context, not validation of these regexes. Bi replaces the duplicate PDF without inheriting the incorrectly identified paper's conclusions or year. Primary sources and WCAG criteria are recorded in the codebook.

`extract_accessibility.py` remains unchanged. Detection requires the existing prefilter and eight-category vocabulary matching. `verifiable` (imperative `shall`/`must` or threshold) remains exclusive to M6 and neither filters samples nor determines human labels. Decisions to exclude standalone `accessible`, use the full Americans with Disabilities Act phrase to avoid Ada/Cardano, and exclude standalone `caption`/`transcript` are preserved. Humans assess meaning rather than treating those exclusions as universal truth: an audio-equivalent transcript can be a legitimate requirement even without detection. Substantive descriptive requirements count without a modal; incidental mentions do not.

**Design fixed before labeling.** `m9_vocab_sample.py` deduplicates by `(file_url_sha16, line_number)` and draws approximately 100 detected lines, seed 42, with disjoint tool/category-set strata. Each category has at least three lines when available. `m9_recall_sample.py` draws approximately 200 nonempty undetected lines from specs with at least one detection. OpenSpec is the default; `--tool all` allows separate supplementary calibration only. Tool is constant in the OpenSpec subset. JSON manifests record stratum population sizes, weights, seed and hashes; no existing file is overwritten. Negative lines also include prose, titles, tables and code, without subjective candidate preselection.

**Estimates and decision.** Overall precision is inverse-inclusion-probability weighted to avoid bias from rare-category oversampling. `TP_estimado = Σ N_positivo,h × precisão_h`; `FN_estimado = Σ N_negativo,j × proporção_positiva_humana_j`; conditional recall = `TP_estimado / (TP_estimado + FN_estimado)`. The positive proportion in the negative sample alone is not recall. `human_categories` records true-positive and false-negative domains for category recall. Categories may overlap and totals are not additive.

Wilson 95% is calculated for stratum-level binomial proportions. Weighted estimates and recall use monotonic propagation of Bonferroni-adjusted Wilson bounds across strata, not Wilson applied to synthetic population counts. These are approximate conservative envelopes per report, without spec/repository-dependence adjustment or finite-population correction; census strata are exact within the frozen universe. There is no simultaneous guarantee across all category reports. Zero observed false negatives does not establish perfect recall. These intervals assess human calibration sampling, not traceability-census p-values.

The rule, written in `m9_analysis.py` before the samples, uses **unrounded** weighted overall precision with detected-line population denominator: ≥80% proceed; ≥60% and <80% tighten weaker categories and resample; <60% rethink. No extractor change is automatic. No recall approval threshold was defined; precision approval neither guarantees sufficient coverage nor authorizes task-outcome analysis. With two coders, report agreement and kappa before adjudication, adopting κ≥0,7 as the project criterion. Without a second coder, do not claim inter-rater reliability.

**Explicit recall limit.** Undetected lines are sampled exclusively from specs with at least one previously vocabulary-detected line. Estimated recall is therefore conditional on this subset, not global corpus recall. Specs without detections, including those expressing accessibility requirements only in uncovered terms, have no selection probability in this design.

**Implication for the exploratory bridge.** This audit does not directly estimate how many repositories were incorrectly classified as lacking accessibility or demonstrate bias direction/magnitude in the `never` association. It therefore cannot show that the observed difference is conservative. That hypothesis requires additional validation of undetected specs and repository-level aggregation. Spec-line validation also does not replace later task-line exposure validation.

This delivery is not the complete traceability-comparison record: `docs/m9_analysis_plan.md` must still be fixed and committed before 9.4. M8/M10 renumbering and bridge migration remain separate work.

**Preparation execution (14/11/2026).** Exported 100 precision lines from a population of 31.792 detected OpenSpec lines in 43 disjoint strata. The negative sample has 200 lines from 933.522 undetected lines in 9.173 OpenSpec specs with detection. `media` has only one detected line in this subset, fully included; a three-line minimum is infeasible without changing the universe. All eight categories remain represented. Both preparation samples had empty human fields; that historical state is preserved in prelabeling copies. Eleven synthetic tests passed, temporary-directory repetition produced SHA-256-identical CSVs and the analyzer blocked execution for missing labels. These numbers describe preparation, not precision or recall results.

### Round-1 analysis and review decision before changing the detector

Round 1 is closed with original labels: 78/100 positives in the precision sample and 4/200 in the negative sample. Weighted precision is **54,00%**, with 17.168,30 estimated true positives over 31.792 detected lines (approximate propagated 95% bounds: 14,22% to 88,31%). **Conditional** recall is **47,90%**, with estimated denominator TP + FN = 17.168,30 + 18.670,44 (bounds: 5,47% to 86,89%). The fixed rule applied to the unrounded weighted value determines **rethink** (<60%). Raw 78/100 does not replace the weighted estimate. Full output is in `data/m9_round1_analysis.txt`, judgments and hashes in `data/m9_user_labels_provenance.json`.

**Reviewer's justification, recorded after round 1.** The researcher reports that codebook rule 6 (mark unresolved cases `0`) led him to reject scenarios and preconditions conservatively, although rule 2 allows tests without `shall`/`must` and prose expressing required behavior. In his assessment, six of 22 negatives are clear false positives (homonyms, sense or incidentalness), while the other 16 are borderline and several likely deserve `1`. He hypothesizes that conservatism lowered the estimate and true precision exceeds 54%; he rejects simply interpreting the result as lexical failure in 46% of cases. This justification, with first-person passages, `role=` and NVDA suggestions and the detailed A–D table, is preserved in `docs/m9_round1_review.md`.

**Methodological status, separate from the account.** The researcher's assessment is not replaced by an agent conclusion: six clear errors is his reading, not completed independent adjudication. Groups are A: six clear errors according to the reviewer; B: six tests; C: five headings; D: five contextual cases. The other 16 are not automatically positive. Observation weights differ; one cannot quantify how much unit or labeling explains the decrease or announce corrected precision before review. The round has 22 negatives among 100 human lines, not 46 observed negatives; 54% is the weighted estimate.

The result characterizes the detector under the line unit, codebook v1 and original judgments, not isolated regex failure. A heading may correctly be negative as a line yet belong to a positive block: changing units changes universe, denominators and estimand. The 22-negative queue is targeted diagnosis, not new representative validation. Consistent review must also consider rule application to positives and the negative sample, avoiding selective correction of apparent errors.

**Recorded decision.** Preserve round 1 without overwriting labels, changing thresholds or modifying the extractor; recover human-review context before choosing vocabulary, unit, codebook or a combination. Adjudication fields stay empty until human judgment. Review by the same researcher is intra-rater, not independent second coding. Current 300 lines become development/diagnostic material; any revised version needs frozen definitions and a new validation sample, not reuse as independent evidence. No 9.4 association is authorized.

**Temporal transparency.** This delivery's commit will postdate labeling. The rule was fixed earlier in the workflow but no prelabeling commit demonstrates preregistration. This is a retrospective versioned record of round 1 and review decision, not retrospective preregistration. Recall remains restricted to specs with detections and does not demonstrate conservative bridge bias.

---

### Bilateral diagnosis with context: preparation, not re-estimation

**Question and design.** To examine changes in both directions (`0→1` and `1→0`), the package now includes all 22 negatives and a random selection of 20 of 78 positives. `m9_review_context.py` ensures available eight-category coverage, seed 42 and random fill, without automatically choosing supposedly borderline cases. A–D groups are original reviewer assignments, not new judgments. Recipe, fields, commands and checks are in the corresponding `reproduction-steps.md` section; the interpretive queue remains in `docs/m9_round1_review.md`.

**Preparation result.** Generated 42 items from 41 specs, text checked against JSONL, ±3-line context and heading hierarchy. The eight categories appear among 20 selected positives; this is diagnostic coverage, not representation of all 39 round-1 positive strata. Revised judgment, categories, justification, reviewer, line-versus-block decision, date and version fields remain empty. No labels were adjudicated and no new precision calculated.

**Limits and decision.** Bilateral review does not authorize replacing 42 labels to re-estimate precision. Negatives have inclusion one within sample negatives; positives use coverage selection then random draw, without calculated individual probabilities. The manifest distinguishes probabilities from selection fraction. Consistent re-estimation requires reviewing all 100 or defining a two-phase estimator. The package does not assess the negative recall sample, change its conditional limitation or authorize 9.4. Showing original judgments may anchor review, so it is neither blinded nor evidence of independent reliability. No chart was produced: this stage prepares evidence for human judgment, not new validity results.

### Record of the researcher-supplied review draft

The 42 revised judgments supplied in conversation were applied only to review fields in `data/m9_review_context.csv`, initially with `reviewer=ai-draft`; the researcher later changed identification to `Andrew`. Andrew is the only identified reviewer, not a second independent evaluator. The script's AI-draft origin remains in provenance, separate from reviewer identity; the change does not establish new blinded adjudication. Intercoder kappa is not applicable. `review_date=2026-11-14` is the local recording/application date, not a proven earlier evaluation date. Round-1 labels remain intact. Specific provenance is in `data/m9_review_draft_provenance.json`; recipe and backups in `reproduction-steps.md`.

**Draft diagnostic result:** one `0→1` change in landingt-P L80 and no `1→0` among 20 selected positives. **11/42** items are marked `block`: **10/22** original negatives and **1/20** original positives. Among original negatives, **9/22** remain `0` and have `block`; the tenth is the sole flip. Nine is therefore not the total `block` count. The other **12/22** negatives have `line_only` and remain `0`. No judgments were changed to force an expected count.

These results describe the supplied draft, not independent human adjudication, corrected precision or proof that unit dominates the weighted decrease. Zero flips among 20 positives does not establish all 78 original positives. Round-1 CSV authorship fields have no explicit AI mark, but absence of a mark does not establish human authorship; provenance establishes researcher supply and automated application, not cognitive origin. No attribution was removed to suggest human evaluation. The next step remains confirming/reviewing the draft with context and explicitly recorded authorship.

### Decision to investigate v2: block unit, definition still draft

**Motivation.** The **9/22** original negatives retained as `0` and marked `block` motivate investigating logical-block coding, with a requirement and subordinate scenarios. The English proposal in `docs/m9_v2_definition.md` retains eight categories and conceptual WCAG mapping, proposes nonoverlapping structural boundaries and semantic disambiguation rules, without changing extractor v1. Coding/sampling unit will be block; traceability unit remains a task-attributed reference, with attribution rules still to be fixed.

**Caveats.** The 9/22 count is single-reviewer diagnosis, not evidence that unit dominates weighted precision loss or a guarantee that all nine belong to valid positive blocks. A–D and `block` overlap: obsidian L449 is both A and one of the nine, so causal decomposition 9 + 6 + 6 + 1 is not established. Neighboring accessibility content may contribute only if included by prospective block boundaries, not convenient proximity. Zero flips in selected positives does not demonstrate no permissiveness elsewhere. No kappa or new precision.

**Decision and status.** Investigate v2, not approve it. The document is **2.0-draft, not frozen**. Initial grammar is implemented/tested in parser `2.0-draft.1`, but structural limitations, task-context attribution, contextual classifier and a sampling plan with new denominators, probabilities and estimators remain to be addressed. No v2 sample has been drawn and no v2 performance measured. The 300 lines and consulted contexts are development/diagnostic, not independent validation. Freezing must precede new measurement with explicit versions and commits. 9.4 remains blocked.

**Structural development execution.** `m9_block_segmentation.py` partitioned **8.657 lines from 41 specs** containing 42 items into **2.766 primary records**, without gaps/overlap and with verifiable hashes. All 42 lines mapped: 34 to requirements, three scenarios, two table rows, one paragraph, one list and one unsupported structure. These are grammar outputs, not accessibility labels or accuracy measures. **88 diagnostics** comprise 56 unsupported records (indented code/quote/pipe structure) and 32 table extensions with a blank line between header and delimiter. This does not measure all Markdown dialect coverage: structures inside already absorbed requirements/scenarios are not recursively diagnosed.

**Regression and transparency.** The first execution stopped before artifact writing because obsidian L449 was `unsupported`, not a table row: the file has a blank line between header and delimiter. A generic extension was then documented and tested on development material, with explicit diagnostics. In the final execution, L449 occupies only `[449,449]`; L451 is bold text, not a Markdown heading, and was not absorbed. The validator reconstructs grammar to check integrity; it is not an independent boundary evaluator. **37 tests passed** (18 new, 19 existing). No performance chart; the boundary table in `docs/m9_blocks_development.md` aids inspection without implying statistical validity.

## Glossary

| Term | Exact definition |
|---|---|
| `done but missing` | ref with `task_done=1`, non-null `anchor_sha` and `exists_at_anchor=0` |
| `exists_at_anchor` | 0 (absent), 1 (present), 2 (ambiguous), NULL (missing anchor ⟺ `anchor_sha` NULL) |
| `anchor_sha` | commit against which the tree was resolved |
| `code_path` | code path cited by the task in `tasks.md` |
| `relative_ext` | relative path with directory and extension (`src/foo.ts`) |
| `bare_ext` | name + extension (`foo.ts`) only, without directory |
| `non_file` | glob / absolute / extensionless |
| `verifiable` | line with `shall`/`must` **or** measurable threshold (ratio, AA/AAA, comparator, number+unit) |
| `never` | file never committed on any branch (`ALL_BRANCHES=True`) |
| `deleted_before_anchor` | file written and removed before the anchor |
| `created_later` | file committed after the anchor |
| `renamed` | file exists under another name (via `--follow`) |
| `alternative_path` | same basename at another path (0 cases) |
| `other` | anchor missing from clone (force-push) or ambiguous (added before anchor without detected deletion/rename) |
| `spec_role` | spec lifecycle role, a pure `tasks.md` directory function (`changes/archive/` = `archived`, `changes/` = `change_proposal`, `specs/` = `living`) |
| `change_proposal` | active change (`changes/<nome>/`): missing rate 17,7% |
| `archived` | completed/archived change (`changes/archive/`): missing rate 9,0% |
| `living` | current spec (`specs/`): no `tasks.md`, zero refs |
| `missing rate` | `exists_at_anchor=0 ÷ completed refs with anchor` (M3, 10,3%); ≠ `never rate` (M8) |

## Decision log

| Decision | Rejected alternative | Reason |
|---|---|---|
| Q1 as core | Q2 or Q3 as core | SpecMine designed for this |
| Trust = motivation | trust = causal conclusion | data do not support causality |
| Drop Q3 | retain Q3 | `is_merged=1` (survivorship bias) |
| Full SpecMine, not GitSkills | download both | GitSkills outside the critical path |
| Three-level taxonomy | Two levels | `bare_ext` is ambiguous |
| `ALL_BRANCHES=True` | default branch only | more conservative/defensible “never” |
| Sample by repo | sample by ref | cost is per repo; nesting |
| Stratified pseudorandom, reproducible draw (`SEED=42`) | Deterministic rule-based selection | Random within strata (`DataFrame.sample`), seed-reproducible; 100+ band as census |
| Local `git clone` | GitHub API | no rate limit; `--follow` for rename |
| Verifiable per line | per spec | correct granularity |
| `%cI` (commit date) | `%aI` (author date) | rebased/squashed commits |
| Report refs **and** repos | refs only | nesting distorts proportions |
| Preserve round-1 labels and result | Overwrite judgments after observing 54,00% | Retain audit trail; new interpretation does not erase original result |
| Review context before regexes | Attribute entire decrease to vocabulary | Unit, interpretation and detector may contribute; causes not yet adjudicated |
| Separate line from block | Automatically turn headings positive | Changing units changes universe, denominators and estimand |
| Preserve reviewer's justification separately from methodological status | Dilute his account or treat it as completed adjudication | Record his reading of six clear errors and 16 borderline cases without turning 16 positive or calculating corrected precision |
| New sample to validate revised version | Reuse 300 lines as independent validation | Current examples become development/diagnostic material |
| Retain round-1 rule and thresholds | Change cutoff after results | Original decision is rethink; review does not authorize post-hoc choice |
| Transparency commit after labels | Call commit prior preregistration | No commit evidence that rule preceded judgments |
| Bilateral package: 22 negatives and 20 random positives with coverage | Review only negatives or subjectively borderline positives | Diagnose conservatism and permissiveness without anticipating labels |
| Positive probability uncalculated, recorded empty | Use 20/78 as individual probability | Category coverage produces unequal inclusion; selection fraction is not individual probability |
| Contextual package diagnostic only, no validity chart | Recalculate precision by simple 42-item replacement | Full review or two-phase estimator required for re-estimation |
| Andrew as sole reviewer, no intercoder kappa | Treat identification change as a second independent evaluator | Reviewer identity and assisted draft origin recorded separately |
| Investigate block-based v2 definition, still draft | Declare weighted unit dominance or approve detector without new evaluation | 9/22 motivates investigation, but causes overlap and weights differ; new sample does not yet exist |

## Consistency audit — 2026-11-15

### Bounded M8 pilot closure — initial decision of 15/11/2026 (superseded below)

This subsection preserves the decision sequence before statements and scope selection. Pending issues and main-audit intentions here are not current status; see the final decision below.

Andrew approved technical review, brief adjudication and a fixed main-audit budget, allowing an additional round only if necessary. Do not confuse process approval with human category adjudication. The canonical diagnostic, account, proposal and pending-issue record is `docs/m8_audit_pilot_review.md`, under `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`; verifiable data and hashes in `data/m8_audit_pilot_review_20261115.json` under the same root.

Review compared snapshot commands/results: shared records identical; only the initial clone lacks a v2 equivalent. Numbering change is a preparation weakness, not demonstrated Andrew error; he reported following protocol without confirming dossier version. Do not rewrite his citations or repeat seven evaluations solely for renumbering. Andrew reported Letícia evaluated on 15/11/2026 and entered the wrong date: preserve CSV and record the account without inventing UTC instants.

P06 exposes an ambiguous incoming-rename-then-deletion rule; P07, removal at the anchor itself. Proposals remain separate and await both humans. P03 may remain unknown due to unavailable anchor. Do not require artificial consensus or use the automated label as an answer key. Prior-knowledge, independence and assistance declarations remain pending; the agent organizes evidence and proposes rules, not a third human reviewer.

Observed effort (82/143 minutes; medians 12/21) makes 80 cases a premature commitment. Fix hours, design, size and limits before selection, not after a convenient result. A small new round only if an essential rule remains inapplicable, with a prior objective and identities excluded from main evaluation. No precision, kappa or performance CIs from training. Preserve responses, classifications and RQs; advance writing in parallel. Deletion contexts reinforce that absence does not imply missing work. Do not add a new mandatory action field or open M9 now.

Closure criterion: traceability or explicit limits; P06/P07 adjudication/uncertainty record; P03 unknown unless supplemented; frozen operational protocol without identified essential ambiguity; originals preserved. **Completed technical review does not mean the pilot is already closed.** See procedure and checks in the canonical record and `reproduction-steps.md`.

Cross-cutting review of README, docs, charts, alt texts and dashboard. Corrected summaries of units, syntax versus existence, categories versus implementation, popularity versus maturity and unvalidated lexical exposure. Historical charts outside the short paper also received corrected captions/notes without data reclassification. Shared code labels never as no addition detected. M7 shows string differences, not proven renames. Historical repository-level testing is separate from task-level H0 and lacks sampling correction. Two charts remain selected for the short paper. Original results/labels/provenance preserved; no 9.4 execution.

### Final scope decision and documentary closure — 15/11/2026

The study lead chose **RQ1 central and RQ2 descriptive of procedure-assigned categories, with no new human audit in this delivery**. This supersedes the earlier intention to fix main-audit budget, size and selection. Do not execute 80 cases or require a new round for the short paper of 24/11/2026. Future classifier evaluation needs its own plan, without a promised size. Frozen RQs remain identical.

Contribution: empirical characterization of absent code paths associated with completed OpenSpec tasks, complemented by procedure-assigned historical composition in the M8 subset and by popularity. Reproducible artifact is support, not proof of validity; novelty relative to literature depends on pending reading. Do not infer absent functionality, actual causes, priority or maturity. Pilot is instrument development, not the main contribution or a performance estimate.

Statements attributed to Andrew Paes and Leticia Batista, both dated 15/11/2026, were supplied by the study lead: P06/P07 adjudicated as `deleted_before_anchor`, with recreation/conflict caveats and explicit inclusion of the anchor itself. P03 remains `nao_determinavel`. Operational revision 1.2 frozen; the historical script is not presumed to implement these rules and no automated classification was replaced. Pilot closed without precision, kappa or performance CIs.

Later corrections confirmed by the lead: Letícia completed forms on **15/11/2026**, not 16/11; both consulted first version/numbering. Both declare no specific prior knowledge, label access, mutual consultation or AI during original completion. AI only for later grammar, formatting and textual-coherence review; identifier “ChatGPT 6.1 Sol” as supplied. Not independent agent verification. Original CSVs/timestamps preserved; do not invent UTC or recalculate duration without basis.

Technical opinion and transcriptions/corrections are respectively in `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_parecer_tecnico_v2.md` and `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`. Earlier technical JSON remains intact and does not record adjudication. Accessibility was removed from the short-paper draft, not historical M9 records. Next work: check calculations and figures, read the eight papers and integrate method, discussion and limitations; no M9, new RQs, commit or push.
