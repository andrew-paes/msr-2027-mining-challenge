# Done but Missing: Measuring the Reference-to-Code Gap in OpenSpec

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**Frozen RQs — version 1.0 (2026-11-15). Source: `docs/research_questions.json`.**

**RQ1 — primary, reference-level census**

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2 — secondary, descriptive/preliminary**

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Accessibility/M9 is outside the short paper's RQs. Historical categories do not establish implementation failure; popularity is not maturity.
<!-- END FROZEN RESEARCH QUESTIONS -->

**Draft — 2026-11-15.** RQ1 is a reference-level census; RQ2 is secondary, descriptive and preliminary. Neither establishes implementation failure or causality. The task-level accessibility association has not been executed.

## Approved contribution and scope — 15/11/2026

The central contribution is an empirical characterization of the absence of code paths associated with completed OpenSpec tasks (RQ1), complemented by a description of the composition of categories assigned by the history-analysis procedure in the M8 subset and across popularity bands (RQ2). The reproduction artifact supports the analyses; reproducibility does not imply that every decision is valid. Novelty relative to the literature still depends on the pending reading.

**No new human audit in this delivery.** M8 categories are procedure outputs, not human-confirmed historical facts, actual causes of absence or evidence of unimplemented functionality. Do not estimate classifier precision from the pilot or generalize unweighted proportions to all missing references.

The purposive seven-case pilot examined evidence presentation and clarified incoming renames followed by deletion and deletions at the anchor itself. This was instrument development, not performance evaluation. P06/P07 were adjudicated; P03 remained unknown. Human revision 1.2 does not modify the procedure that produced the results below. Record: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`.

## RQ1 — The reference-to-code gap (primary, census)

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

Among 332,168 code references attached to tasks marked complete and having a non-null anchor, 34,227 (10.3%) were recorded as absent at the anchor commit (`exists_at_anchor=0`). The historical denominator includes 119 ambiguous references (`exists_at_anchor=2`); 297,822 were recorded as present. An additional 8,746 completed references without an anchor are excluded and reported separately. References, not distinct tasks or files, are counted.

| Group | Absent / with anchor | Rate |
|---|---:|---:|
| Total | 34,227 / 332,168 | 10.3% |
| Active change (`change_proposal`) | 9,062 / 51,174 | 17.7% |
| Archived change (`archived`) | 25,159 / 280,869 | 9.0% |
| Residual (`non-openspec` path role) | 6 / 125 | 4.8% |

The active-change rate is nearly twice the archived-change rate. Archived changes nevertheless account for 73.5% of absent references because their denominator is much larger. Lifecycle roles are operationally derived from artifact paths; this comparison does not establish a causal lifecycle effect.

**Path format.** Among absent references, 17,799 have a relative path with an extension and 13,326 have a bare filename with an extension (31,125, or 90.9%, approximately 91%). The remaining 3,102 comprise globs (2,041), extension-less bare names (807), and absolute paths (254). This taxonomy describes syntax, not actual file existence, semantic validity or resolver accuracy. The remaining forms are not necessarily meaningless, and a bare filename may be ambiguous.

**Figure 1.** `../data/chart_paper_gap.png` shows total, active and archived absence rates with numerators and denominators. The total includes the residual group and ambiguous states. No sampling intervals or p-values are attached to these census proportions.

**Proposed caption:** proportion of references recorded as absent among references associated with completed tasks with a non-null anchor, overall and by artifact-path role. Each group has its own denominator. The total includes 119 ambiguities and the residual of 6 absent/125 references; 8.746 references without an anchor are excluded. These are not counts of distinct tasks or files or proof of missing functionality.

## RQ2 — Repository-history categories (secondary, descriptive and preliminary)

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

The stratified repository sample selected 152 repositories from a frame restricted to missing references with relative paths and extensions (`relative_ext`). The results contain 1,298 classified references from 137 repositories; 15 sampled repositories have no classified results following the reported clone failures. Their specific failure causes are not established by the results CSV.

| Procedure-assigned category | n | % |
|---|---:|---:|
| `never` | 707 | 54.5 |
| `deleted_before_anchor` | 383 | 29.5 |
| `created_later` | 120 | 9.2 |
| `renamed` | 53 | 4.1 |
| `other` | 35 | 2.7 |
| **Total** | **1,298** | **100.0** |

No observations were assigned to `alternative_path`. The sum of `never` and `deleted_before_anchor` is 1,090/1,298 (84.0%); this is a sum of assigned categories, not proof of non-implementation.

Composition differs across repository **popularity** bands: in 0–9 stars, `deleted_before_anchor` (46.2%) exceeds `never` (40.9%); `never` is 56.4% in 10–99 stars and 58.8% in 100+ stars. Stars are not a validated measure of maturity, quality or seriousness.

**Figure 2.** `../data/chart_by_bucket.png` shows procedure-assigned composition by star band (247, 486 and 565 classified references, respectively). The observed `never` share increases and `deleted_before_anchor` decreases across these bands. These are unweighted proportions of observed references, not population estimates or proof of non-implementation. Clone failures limit coverage even in the 100+ band, where all frame repositories were selected but not all yielded results.

**Proposed caption:** unweighted composition of categories assigned by the historical procedure to missing references with relative paths and extensions, by popularity. `never` means no addition detected in the recovered history, not functionality that was never implemented. Category names are those of the historical automated run, not confirmation that the script implements human codebook 1.2. Results cover 44/50, 41/45 and 52/57 selected repositories per band; no specific cause of incomplete coverage is established by the CSV. No performance validation through a new human audit.

**Supporting table:** M8 coverage in `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_sample_coverage.md`, generated by `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m8_sample_coverage.py`. Inclusion in the body depends on space; it does not require a third figure. The PNGs were simplified for presentation, but final legibility must still be checked at the manuscript's actual size; passing the technical checker alone does not guarantee readability in one column.

**Short-paper figure selection.** Use only Figures 1 and 2. Report global M8 proportions in the table above. Accessibility/M9 is outside this short; its historical results remain in the dedicated project records. `chart_outcomes.png`, `chart_bridge.png`, `chart_bridge_repo.png` and the older `chart_census.png` remain project artifacts but are not figures in this short.

**Interpretation and limitations.** `never` means no addition was detected for the resolved path in the recovered Git history searched by the procedure (`--all`), not that functionality was never implemented. The history search spans retrieved refs, not all historical or inaccessible branches. A deletion category reflects detected prior history, not non-implementation. The procedure does not propagate Git command failures distinctly from empty output; temporal rules use commit dates without establishing anchor ancestry, and rename/basename handling requires further validation. Categories are not independently adjudicated ground truth. The observed proportions are unweighted and describe classified references, not population estimates for all missing references or bare filenames.

## Limitations and future work

The main measurement limitation for RQ2 is that procedure-assigned historical categories have not undergone a new human performance evaluation. The development pilot does not resolve this limitation. A future evaluation requires a separate sampling and analysis plan, excluding development cases; no audit size is promised here. Accessibility/M9 is outside the present contribution; its separate plans and historical results remain project records, not findings of this short.

- Extending traceability beyond OpenSpec requires a comparable, validated completion/anchor measurement; the multi-tool lexical observation does not provide that measurement.
- Population estimation for M8 requires reconstructing inclusion probabilities by star band **and language**, addressing nonresponse, and defining the eligible reference population. Aggregate band fractions alone are insufficient.
- Audit the 15 unavailable sample repositories and assess nonresponse sensitivity; audit and validate the history classifier, then extend coverage to ambiguous bare filenames with explicit resolution rules. Do not infer deletion/privacy or missingness mechanisms solely from clone failure.

No claim of first-ever measurement, causal AI attribution, or proven implementation failure is made.
