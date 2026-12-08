# M9 analysis plan — prospective protocol

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**Frozen RQs — version 1.0 (2026-11-15). Source: `docs/research_questions.json`.**

**RQ1 — primary, reference-level census**

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2 — secondary, descriptive/preliminary**

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Accessibility/M9 is outside the short paper's RQs. Historical categories do not establish implementation failure; popularity is not maturity.
<!-- END FROZEN RESEARCH QUESTIONS -->

**Recorded:** 2026-11-15. **Status:** the decisions below are fixed; the M9 association has not been executed.

This document records decisions for the task-level accessibility × traceability question. It is not a preregistration preceding the already observed historical M3/M8 results or lexical validation. The protocol still needs the details and criteria below before analysis; recording this file does not authorize 9.4.

## Fixed decisions

- **Primary unit:** task, not reference. Reference-level analysis will be secondary.
- **Exposure A=1:** a task classified as accessibility-related by a procedure still to be implemented and validated. A=0 requires a negative classification, not merely the absence of a link.
- **Y=1:** at least one eligible reference is confirmed absent at the anchor (`exists_at_anchor=0`). Do not use `never` as a substitute.
- **Y=0:** all eligible references are present and no unresolved issue prevents determining the outcome.
- **Partial observation:** one confirmed absence determines Y=1 even if another reference has an unknown state; without confirmed absence and with an unresolved issue, Y remains unknown, never zero.
- **Unknown exposure:** excluded from the primary comparison, counted separately and considered in sensitivity analysis. Absence of a link does not mean absence of accessibility.
- **Primary universe:** completed tasks with an eligible reference, usable anchor, determinable outcome and known exposure. Tasks without references are not presence cases.

With p1=P(Y=1|A=1) and p0=P(Y=1|A=0), H0: p1=p0; H1: p1≠p0. The contrast is associational, not causal; reference absence does not prove implementation failure.

## Required outstanding work before 9.4

1. Define stable task identity, subtasks, deduplication, revisions and multiple anchors.
2. Define reference eligibility, normalization and unresolved states; audit resolution at the anchor.
3. Implement and audit the spec → block → task → reference bridge, with explicit coverage, ambiguities and unknowns. A change-level join does not establish attribution to a task item.
4. Review the segmenter and v2 draft codebook, implement the contextual classifier and freeze the candidate version before the new sample. Development cases are not independent validation.
5. Fix sampling, weights, size, approval criteria and disagreement handling before labeling. Validate final exposure in tasks, including negatives and regions without detection. Do not extrapolate conditional recall to global recall. A single reviewer does not provide inter-rater agreement.
6. Complete and fix the statistical plan before inspecting the association: target population, exclusions, primary effect measure, complementary measures, repository dependence, sensitivities and possible confounding. Distinguish corpus description from inference to a broader population/process; do not introduce p-values into purely census analyses.
7. Fix the presentation of denominators, inclusion flow, unknowns and sensitivities (task/reference unit, number of references, exposure errors and partially observable cases).

There is no GEE requirement or introduction of `statsmodels` (prohibited in the project). The choice of inferential method remains pending; this does not authorize treating tasks from the same repository as independent.

## Separation from the short paper

The short paper uses the reference-level census (RQ1) and descriptive/preliminary M8 historical categories (RQ2), with no new human audit. Accessibility/M9 is outside the short paper's results, as a separate historical/future line of work. The weighted precision of 54% from round 1 on OpenSpec lines led to **rethink**; it does not validate task- or repository-level exposure. Historical results do not answer H0/H1 above. Task-level implementation/validation is deferred to later work. Fix and commit the complete plan before 9.4; no commit/push is performed in this delivery.
