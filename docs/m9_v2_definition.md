# M9 v2 definition: logical accessibility requirement blocks

## Status and scope

**Status: DRAFT, not frozen.** Version: 2.0-draft. Recorded on 2026-11-14, after inspecting round-1 results and the contextual diagnostic. Development segmenter `m9_block_segmentation.py` now implements parser `2.0-draft.1`; no accessibility block classifier has been implemented, no new sample has been drawn, and no v2 performance has been measured. This document is a proposed operational definition, not a retrospective preregistration or evidence that v2 improves accuracy.

Primary scope remains OpenSpec. Eight categories and their conceptual WCAG 2.2 mapping remain those in `accessibility_codebook.md`. The actual v1 extractor and its M6 verifiability rule are unchanged. This draft does not authorize the task-level association analysis in M9 section 9.4.

## Motivation and evidential limits

The contextual review records nine of the 22 originally negative lines as still negative under v1 but associated with relevant neighboring block content. One additional originally negative line changed to positive, while the 20 selected positives remained positive. These are single-reviewer diagnostic judgments, not independent inter-coder agreement; no kappa is available.

The diagnosis motivates investigating context and segmentation. It does **not** establish that coding unit dominates the weighted precision loss, that neighboring content necessarily belongs to the same logical block, or that nine cases automatically become v2 positives. Original groups A-D overlap the line/block distinction: one group-A item is also a retained negative marked `block`. Do not sum these as mutually exclusive causes. Round-1 results, labels, and inclusion weights remain preserved.

## Three distinct units

1. **Detection and human coding:** one logical block, defined structurally below, with a binary accessibility label and zero or more category assignments.
2. **Validation sampling:** one unique logical block, not one keyword occurrence or matched line. Multiple vocabulary hits inside a block do not create multiple sample units.
3. **Traceability analysis:** remains a code reference assigned to a task. A contextual block label must be mapped back to the task without changing the reference-level outcome or denominator. A block containing several tasks must not automatically expose all tasks; that attribution rule requires a separate prospective task-level definition.

## Structural segmentation rules

Segmentation must be independent of accessibility keywords, human labels, anchor outcomes, and classification results. It must produce non-overlapping spans, with each nonempty source line assigned once to a block or an explicitly recorded non-block class. Preserve source line numbers and source content hashes.

Apply the following structural precedence:

| Structure | Proposed block boundary |
|---|---|
| Explicit requirement section | Requirement heading, statement, and subordinate scenarios, until the next heading at the same or higher level. A scenario inside that section is not separately sampled. |
| Scenario outside an explicit requirement section | Scenario heading and body until the next scenario at the same structural level or a same/higher-level heading. |
| Task checkbox outside the structures above | Task item, continuation paragraphs, and nested items, ending before the next sibling item or higher-level structure. |
| Other requirement/list item | Item and subordinate continuation, ending at the next sibling or enclosing boundary. |
| Table outside the structures above | Each data row is a distinct block. Header/separator rows are recorded as structural context, not independent requirements. |
| Unstructured prose | A paragraph bounded by blank lines or a structural boundary. |
| Standalone heading | A structural/heading-only span; not positive merely because of an accessibility word. |
| Code fence outside a containing block | A recorded code span, not merged with unrelated neighboring prose. It can supply an implementation example only when the product accessibility obligation is substantively established. |

**No adjacency shortcut:** do not merge a table row with a later accessibility section merely because it is nearby. A heading can anchor a positive requirement block only if it belongs to that block and its content supports a substantive obligation, test, or remediation.

### Executable development grammar: parser 2.0-draft.1

The implemented subset is tested on synthetic fixtures and the 41 specs containing the 42 diagnostic lines. This is development evidence, not independent boundary annotation or accessibility validation.

- Physical lines are LF-delimited, with CRLF retained; a terminal LF terminates the last line rather than introducing a phantom line. Body and source hashes are SHA256 over the exact UTF-8 text, without newline normalization. Unicode line separators inside text are not physical boundaries.
- Headings use ATX levels 1-6 with up to three leading spaces and a space/tab after the hashes, or a single-line Setext title followed immediately by `=+`/`-+`. Indented code, blockquotes and list-nested headings are not interpreted as section headings. Optional ATX closing hashes are stripped from the title, not the body.
- A requirement title begins with singular `Requirement` or `Requisito`, case-insensitively, followed by whitespace, colon or end of title. Remaining title text, including identifiers, is unrestricted. Plural `Requirements`, `Accessibility Requirements`, and bold labels are not explicit requirement headings. Scenarios analogously begin with `Scenario`, `Cenário` or `Cenario`. Other languages/spellings are not recognized by this version.
- A requirement section ends before the next heading at the same or higher level and owns its nested structures. An orphan scenario also stops before the next recognized scenario, even if that scenario has a deeper heading level. A section with only headings/blank lines remains structural rather than a requirement/scenario content block.
- Fences use three or more backticks/tildes, with up to three leading spaces; closure requires the same character and at least the opening length, followed by whitespace only. Backtick opening info strings cannot contain backticks. An unclosed fence extends to EOF and emits a diagnostic. Headings inside fences are ignored. Four-space/tab-indented fences are not parsed as top-level fences.
- Lists use `-`, `+`, `*`, or decimal markers followed by `.`/`)`, then whitespace. A task starts with `[ ]`, `[x]` or `[X]` followed by whitespace/end. Deeper items and continuations remain with the parent. A same/less-indented list item or a heading terminates it. Blank-separated continuation requires deeper indentation; before a blank, ordinary lazy text continues the item, but top-level pipe/quote/fence structures terminate it. Nested Markdown is not recursively resegmented.
- Tables require at least two pipe-separated columns and a delimiter row of three or more hyphens per cell, with optional edge colons. Outer pipes are optional; backslash-escaped pipes are supported. Inline-code pipes are not supported. Each contiguous data row is a separate block, with the header/delimiter range referenced as context. Column-count mismatches are diagnosed. **Development extension:** blank lines between header and delimiter are accepted, retained in the structural header span, and explicitly diagnosed as `table_header_blank_gap_extension`. This extension was added after the first smoke run exposed this form in obsidian; it is not a per-spec exception or a frozen rule.
- Standalone unrecognized pipe structures, indented code and blockquotes are retained as `unsupported` records with diagnostics; thematic separators and blank runs are structural records. Remaining consecutive ordinary lines form paragraphs. Outer requirement/scenario ownership takes precedence over these fallback types, so diagnostic counts do not constitute a census of unsupported syntax inside already owned sections.

Every source line belongs to exactly one primary record, including whitespace and structural records. Auxiliary ancestor-heading/table-header references may overlap other primary records; they never duplicate primary coverage and never become accessibility evidence automatically. `record_class` distinguishes structural and content records, not positive and negative labels. Stable IDs hash the spec identity (including repository/path/tool), exact source/body hashes, inclusive interval, and parser version.

`--validate` checks primary coverage, ordering, non-overlap, exact bodies/hashes, IDs and canonical structure/context/metadata. Canonical reconstruction is an integrity check against the same grammar, not an independent assessment that boundaries are semantically correct. Unsupported cases remain visible; no eligible sampling frame is approved by this check. Grammar changes require a parser-version update and renewed development artifacts before freezing.

No arbitrary truncation of long blocks is allowed without a prospectively fixed rule and accounting of affected spans. A validation frame must report excluded/unsupported structures and mapping coverage rather than dropping them silently.

## Body versus auxiliary context

The block body is the coding unit. Ancestor headings and table headers may clarify terminology or relationships but must be stored separately with their own line ranges. They cannot create a requirement absent from the block. Unrelated siblings, following requirements, repository-wide accessibility goals, and the mere presence of a positive nearby block must not automatically make a block positive.

Human coding asks whether the block specifies, tests, or remedies substantive accessibility behavior under the core definition in the v1 codebook. A test/precondition may contribute when interpreted within its own scenario, but incidental DOM selectors, tool names, and setup statements are not sufficient alone. Human ground truth is not restricted to the frozen vocabulary. Unresolved ambiguity must be recorded with rationale rather than silently resolved by borrowing content outside the block.

## Category and disambiguation rules

The categories remain `compliance`, `assistive_technology`, `interaction`, `visual`, `media`, `semantic`, `motor_cognitive`, and `general`. They may overlap; do not automatically add `general` to every positive. Mapping is conceptual, not an exhaustive WCAG conformance audit.

- **`role=`:** require a UI semantic role or programmatic relationship/state relevant to accessibility. Authorization, organizational roles, configuration roles, and domain roles such as `student` are not accessibility. Merely using an ARIA selector for a functional scraper/test does not establish an accessibility obligation. Native semantic controls can be positive without an ARIA keyword.
- **NVDA, JAWS, VoiceOver and similar names:** require assistive-technology meaning supported by the body or allowed auxiliary context. Tickers, fixtures, product names, and unrelated audio features are excluded. Do not remove legitimate screen-reader requirements solely because the name can be a homonym.
- **Keyboard shortcuts:** productivity shortcuts alone are not enough. Requirements for keyboard operability, focus, escape from traps, or equivalent input access are included when substantive.
- **Plain language:** require supported accessibility/comprehension purpose, such as cognitive-disability support or an explicit accessibility criterion. Generic nontechnical audiences or documentation style alone do not suffice. Disability need not be explicitly named when the required behavior otherwise establishes an accessibility criterion.
- **Tables, reports, release notes and headings:** format alone neither guarantees nor excludes accessibility. Distinguish substantive product obligations/tests/fixes from bibliographic headings, category inventories, tags, and incidental mentions. An isolated heading remains insufficient; its own logically contained body may establish the obligation.
- **Existing exclusions:** the adjective `accessible`, bare ADA, captions and transcripts do not automatically establish accessibility. Their contextual meaning may nevertheless support a human positive when substantive; do not equate v1 lexical exclusions with universal negative ground truth.

These are semantic rules. Before measuring a revised detector, freeze how evidence is translated into executable gates, their context boundaries, and category assignment. Do not claim a context-aware regex implementation exists yet. Any added coverage vocabulary requires a versioned specification and an independent new validation, not silent modification of v1.

## Verifiability and labels

The M6 `verifiable` flag (`shall`/`must` or a measurable threshold) is not a v2 exposure gate or human-label requirement. Descriptive obligations and substantive accessibility tests can be positive without a modal or threshold.

Use binary human labels `1` and `0`, category assignments for positives, and separate fields for uncertainty, rationale, reviewer, date, and definition version. A new block definition does not retroactively alter v1 line labels. Only an independent second coder can support an inter-coder reliability analysis; a single reviewer confirming an AI-assisted draft is not such an analysis.

## Identifiers, frame, and denominators

Each block must store spec SHA16, repository/path/tool, source content SHA256, inclusive start/end lines, block kind, body text, auxiliary context ranges, parser version, and a stable block identifier derived from source identity, span, and parser version. Assert non-overlap and report source lines not covered by eligible blocks.

Precision denominator: detected eligible blocks in the frozen block frame. Recall denominator: all human-positive blocks in the stated validation universe, estimated using the registered sampling design. Multiple hits count once per block. Deduplication rules across specs and exclusion of development blocks must be declared, without collapsing distinct repository/spec identities by text alone.

If negative sampling is again restricted to specs with at least one detection, recall remains conditional and cannot be called global. Assessing wholly missed specs requires a separate frame with nonzero selection probability for those specs. A change of coding unit does not resolve that limitation by itself.

## Development material and new validation

All 300 round-1 lines, the 42-item contextual package, and the contexts used to develop v2 are development/diagnostic material. They must not be reused as independent validation. Before drawing a new sample, specify how candidate blocks overlapping consulted development spans are excluded and what target population remains. Any broader spec/repository holdout rule must also be fixed prospectively.

Do not inherit the fragmented 43-stratum design automatically. Register new block populations, strata, allocation, inclusion probabilities, estimators, uncertainty calculations, and precision/recall decision criteria in a separate sampling plan. Do not choose a threshold or sample size after inspecting new labels. This document does not supply that plan or a two-phase estimator for the partially reviewed v1 sample.

## Freeze and change-control gates

1. Resolve the draft structural grammar and task-attribution boundaries; approve this definition with a version/date and commit reference.
2. Implement segmentation and any detector changes on development material only; test span boundaries, context leakage, duplicate hits, unsupported structures, and deterministic identifiers.
3. Freeze the executable parser/detector versions and source hashes before evaluating a new validation sample.
4. Register the block-level sampling/estimation plan and decision rules; then draw new samples and obtain human judgments.
5. Report v1 and v2 separately. Subsequent changes require a new version, a reason, and explicit separation of development and evaluation.

Until those gates are complete, status stays **DRAFT**. There is no v2 accuracy result, approved new exposure classifier, frozen new sampling frame, or authorization to run the M9 association analysis. Reproduction commands belong in `reproduction-steps.md`; motivation and interpretation belong in the M9 analysis of `reasoning.md`, referencing this definition rather than duplicating it.