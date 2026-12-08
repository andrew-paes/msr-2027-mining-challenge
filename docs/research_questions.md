# Frozen research questions — scope contract

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**Frozen RQs — version 1.0 (2026-11-15). Source: `docs/research_questions.json`.**

**RQ1 — primary, reference-level census**

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2 — secondary, descriptive/preliminary**

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Accessibility/M9 is outside the short paper's RQs. Historical categories do not establish implementation failure; popularity is not maturity.
<!-- END FROZEN RESEARCH QUESTIONS -->

**Version 1.0, frozen on 2026-11-15.** This is the scope contract for the short paper *Done but Missing: Measuring the Reference-to-Code Gap in OpenSpec*. The single textual source is `docs/research_questions.json`; `check_research_questions.py` checks the copies in the documents. The PT/EN versions are corresponding canonical wordings, not different questions. The documentation displays the canonical English wording; the original Portuguese wording remains in the JSON source.

## Fixed interpretation

- RQ1: the unit is a reference associated with a completed task, with a non-null anchor; presence/absence follows the dataset. Keep ambiguities and exclusions explicit. Active/archived changes are operational artifact-path roles, not inferred maturity states.
- RQ2: the observed M8 universe with `relative_ext`; procedure-assigned composition and descriptive comparison across 0–9, 10–99 and 100+ star bands. These are not automatically weighted population estimates. This is not a direct investigation of semantic implementation, intent or location in PRs.
- **Delivery scope confirmed on 15/11/2026:** no new human audit. The pilot was closed as instrument development; RQ2 describes procedure-assigned categories, not validated performance. A possible future audit, repository-level distribution and sensitivity analyses do not create new RQs. Inference is not required by this formulation.
- Accessibility is historical/exploratory and M9 is conditional future work, not RQ3 of the short paper. Spec size is an optional extension, not a requirement.
- Results, strength of evidence and discussion may change with an audit without changing the question. Do not preserve incorrect conclusions just to keep the plan.

## Exceptional change rule

Do not change the questions for stylistic preference, analytical convenience, a nonsignificant result or the inclusion of another technique. Propose a change only if a demonstrated construct, data, eligibility or feasibility problem materially compromises the paper's validity or contribution.

Before any change: record the problem and evidence, impact on results, alternatives that preserve the RQs and why those alternatives are insufficient; obtain Andrew's explicit approval and review with the advisor when available. Version the new decision, preserve the previous wording in the history and update the single source, copies, tests and manuscript together. Do not edit only one document or retrospectively reinterpret the decision.

Preserved historical passages must be labeled historical/superseded. Local milestone questions do not replace the RQs. External documents in Downloads are historical sources, not the current contract; any future export must use the canonical wording.

## Verification

At the project root, run `python -B check_research_questions.py`. The check detects differences between copies; it does not prevent deliberate simultaneous editing of the source and documents. The approval rule above remains necessary.

## History

- 2026-11-15, v1.0: consolidated active/archived RQ1 and historical-category RQ2 plus composition by popularity. Corrected the omission of this second part from the results draft. The historical accessibility hypothesis was not promoted to a short-paper RQ. No changes to M8 data or labels.
