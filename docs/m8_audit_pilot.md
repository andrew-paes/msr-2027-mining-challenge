# M8 audit — pilot protocol

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**Frozen RQs — version 1.0 (2026-11-15). Source: `docs/research_questions.json`.**

**RQ1 — primary, reference-level census**

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2 — secondary, descriptive/preliminary**

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Accessibility/M9 is outside the short paper's RQs. Historical categories do not establish implementation failure; popularity is not maturity.
<!-- END FROZEN RESEARCH QUESTIONS -->

**Version:** operational revision 1.2, frozen on 2026-11-15 after the P06/P07 statements. **This is not independent classifier validation.** This revision documents the instrument developed; it does not modify the script or historical classifications.

**Current status:** pilot closed as instrument development; P06/P07 adjudicated and P03 indeterminable. Statements and corrections in `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`. There will be no new human audit in this delivery: RQ2 describes procedure outputs with explicit limitations. The collection instructions below document the original round; rules 1.2 postdate collection. Do not overwrite responses or attribute the revised version to the original evaluations.

## Objective and scope

Train Andrew and Letícia, test evidence and make the codebook understandable. There are seven real references from seven repositories, selected for diversity of historical categories with deterministic SHA-256 ordering. Selection is purposive, not probabilistic. IDs P01–P07 do not reveal categories. The initial intention to prepare a main evaluation is not a short-paper requirement; a new audit was removed from scope.

Do not calculate precision, kappa or validation intervals from this training. The operational revision is frozen; any future evaluation requires a new plan and exclusion of the identities used in development. There is no main human population/sampling design to define in this delivery.

**Unit:** one M8 row identified by repository, referenced path, artifact and anchor. This is not a judgment of task implementation. Do not evaluate accessibility/M9.

## Files and separation

Root of the packages to distribute: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot_v2`.

The directory `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot` is an initial technical snapshot with less readable presentation; do not distribute it. Version v2 displays text outputs and preserves raw data separately. No human response had been filled in during preparation. In collection, six cases have recovered evidence and P03 has an unavailable anchor; the latter trains handling of unknowns, without imputation.

- Andrew receives only the `Andrew` subfolder and this protocol.
- Letícia receives only the `Leticia` subfolder and this protocol.
- `COORDENACAO_NAO_COMPARTILHAR` contains identity and historical labels: do not open it before submitting independent judgments.
- `collection_status.json` records collection availability, without categories.

Folder separation is a convention, not access control. The distributor must send separate copies. Andrew may already know historical data; record prior knowledge in `blockers`. Blinding cannot be guaranteed retrospectively.

Each folder has seven Markdown dossiers, an individual UTF-8-with-BOM `respostas.csv` and brief instructions. Forms start without judgments. Do not edit dossiers or fill in the other reviewer's file. Use a spreadsheet that preserves UTF-8 or a text editor; do not change IDs or column names.

## How to evaluate each case

1. Record `started_utc` and start a timer. Read the reference, artifact and anchor.
2. Check availability and return codes. Failure/timeout is not evidence of absence.
3. Read the artifact at the anchor, if recovered. Extraction does not necessarily identify the exact line or prove that the reference is semantically a file. If there are multiple occurrences or insufficient context, record the ambiguity.
4. Judge path interpretation. The operational path shown reproduces a resolver rule, not an imposed interpretation. Record a plausible alternative and evidence if necessary.
5. Check the exact entry in the anchor tree. A basename match in another directory is not presence of the exact path; it may motivate doubt about resolution.
6. Examine additions, removals and renames. Dates alone do not establish ancestry. `merge-base --is-ancestor A B`: return 0 confirms A is an ancestor of B; 1 denies it; any other return is an error. Do not infer a before/after relation when commits are on divergent branches.
7. Fill in all judgment fields with IDs E001 etc. and justification. An empty list of additions only supports the category limited to the searched history if the command succeeded and the scope is adequate.
8. Record time and `finished_utc`. If unable to resolve the case, mark it indeterminable and explain. Do not spend hours on a case: after about 15 minutes, record the doubt and request additional material.

Git execution knowledge is not required to read the dossier. If outputs are insufficient or hard to understand, that is a pilot finding: record it and request additional material. Do not guess the answer.

## Fields and allowed values

| Field | Values / instructions |
|---|---|
| `case_id`, `reviewer` | Prefilled; do not change |
| `started_utc`, `finished_utc` | ISO 8601, e.g.: `2026-11-16T13:00:00Z`; do not invent times retrospectively |
| `minutes` | Approximate time spent on the case |
| `evidence_sufficient` | `sim`, `parcial`, `nao` |
| `path_interpretation` | `claro`, `ambiguo`, `nao_determinavel` |
| `anchor_state` | `presente`, `ausente`, `ambiguo`, `nao_verificavel` |
| `history_category` | One category below or `nao_determinavel` |
| `evidence_ids` | Relevant E### IDs, separated by semicolons |
| `justification` | Explain path, tree and trajectory; cite commits if necessary |
| `blockers` | Failures, insufficient context, history limits, prior knowledge; `nenhum` if none |

## Operational historical codebook — revision 1.2

The rules below incorporate clarifications approved after the original round. They are more explicit than the historical script; they do not demonstrate that it executes them. Differences may arise from the rule or its execution; they are not automatically code errors. No original result is rewritten.

| Category | Required evidence |
|---|---|
| `renamed` | A detected rename involving the path and a plausible trajectory explaining its absence at the anchor; distinguish incoming and outgoing renames and record source/destination and temporal/ancestral relation. An incoming rename does not alone determine this category: if subsequent deletion explains absence without recreation or a relevant unresolved conflict, use `deleted_before_anchor`. A rename on any branch is not sufficient by itself. Git similarity does not prove functional equivalence. |
| `created_later` | Absent at the anchor and added in a descendant of the anchor, without recovered evidence of relevant prior existence. Record limits if there are multiple branches or additions. A later date alone is insufficient. |
| `deleted_before_anchor` | Evidence of existence and removal in an ancestor of the anchor **or at the anchor commit itself**, consistent with absence there: **removed by the anchor, inclusive**. Distinguish the two boundaries in the justification and record any recreation or movement. Equality does not prove strict precedence; an earlier date alone is insufficient. Deletion has no automatic priority over unresolved conflicting trajectories. |
| `never` | No addition detected for the interpreted path, with successful commands and documented recovered history. This does not mean never implemented or absent from deleted branches. If scope is insufficient, use indeterminable. |
| `other` | Sufficient evidence to characterize a case outside the categories above, with explanation. Not a container for collection failures. |
| `nao_determinavel` | Insufficient evidence, unresolved conflict, missing anchor, path without a reliable interpretation or multiple trajectories without a supported decision. |

If more than one category seems defensible, do not force priority: record `nao_determinavel`, alternatives and evidence. If the reference is present, record `presente`; do not force an absence trajectory, and explain the inconsistency. Do not use `alternative_path` as an active category: record the alternative in the justification and the path uncertainty.

## Dossier limitations

- Current clone snapshot, not a guaranteed reproduction of July history.
- All refs retrieved by the clone are recorded; these are not every possible project history.
- Complete tree with NUL separators displayed as line breaks: it may be extensive; search the path and use the derived exact comparison without treating it as a human judgment. Raw output is preserved separately in coordination.
- Clones without checkout may show many `D` entries in `status --porcelain`. This is not evidence of historical removals: the relevant state is the anchor-commit tree, not the working directory.
- Up to 60 addition/removal events have ancestry tests; the dossier reports coverage. Request supplementary evidence if a relevant event is missing.
- The blinded package has no suggested historical classification or rerun result. Full drift control will remain separate for coordination before the final comparison with the classifier.
- The generator does not fill in judgments. Assistance actually used by participants must be declared; its absence cannot be asserted merely by inspecting CSVs. Commands and outputs are not a gold standard.

## Requests for additional evidence and adjudication

Send only case_id and the factual question to the coordinator, not the hypothesized category to the other reviewer. Additional evidence must be delivered identically to both and identified as E-extra, with a date. Do not silently update the snapshot.

After both submit dated copies, preserve original responses. Only then compare responses, discuss disagreements and record: case, differing fields, evidence, decision (or unknown) and proposed codebook change. The automated label may be revealed after the first human discussion, as a comparison, not an answer key. Pilot agreement serves to debug rules, not validate performance.

## Individual instructions

**Post-submission — completed:** P06/P07 statements and provenance confirmations recorded separately. Both confirm the first version/numbering and absence of specific prior knowledge, label access, mutual consultation and AI during original completion. AI declared only for the later review of grammar, formatting and textual coherence. These are declarations transmitted by the study lead, not independently verified by the agent. Do not redistribute the seven cases or start another round: a new audit is outside this delivery; 80 references is not a commitment.

**Evidence references:** record the package version alongside E###. The ID alone is snapshot-local and changed between the two collections. For future distributions, freeze the package and hashes; reuse an identifier only for identical content, documenting any addition/replacement. The initial/v2 correspondence is in the report; do not renumber already distributed dossiers.

### Andrew

1. Open only the `Andrew` folder and this protocol; do not open coordination or `classification_results.csv` to look for answers.
2. Complete your seven cases without consulting Letícia. Declare any previously known case.
3. Do not send her your spreadsheet, categories or impressions during this round.
4. When finished, submit a dated copy of `respostas.csv`; retain the original.
5. Arrange discussion only once Letícia's submission is also preserved. If you distribute extra evidence, do not add your interpretation.

### Letícia

1. Receive only the `Leticia` folder and this protocol; access to the entire project is unnecessary.
2. Read the seven cases and complete your `respostas.csv` independently.
3. Do not consult Andrew's responses or automated labels. Record doubts, including difficulty reading Git outputs.
4. Submit a dated copy before discussing categories. Blocked or ambiguous cases may remain indeterminable.
5. In the joint meeting, explain your evidence and help improve the rules; artificial consensus is unnecessary.

## Technical reproduction

Generator: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m8_audit_pilot.py`.

The generator refuses existing output to avoid overwriting responses. Do not run `clone_classify.py` to prepare the pilot. Do not recreate packages after distribution without versioning and notifying both reviewers.

```powershell
python -B 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m8_audit_pilot.py' --output 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot_v2' --cache 'C:\Users\andre\source\repos\msr-2027\m8-audit-cache' --clone
```

Clones remain outside the research repository. Original M8 outputs and the extractor are not modified. Exclude the manifest's seven SHA-256 identities from the future main sample, documenting the remaining population. Do not apply the planned main-sample weights/sizes to the pilot.
