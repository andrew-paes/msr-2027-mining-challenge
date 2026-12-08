# Related-work plan

<!-- BEGIN FROZEN RESEARCH QUESTIONS v1.0 -->
**Frozen RQs — version 1.0 (2026-11-15). Source: `docs/research_questions.json`.**

**RQ1 — primary, reference-level census**

How frequently are code references attached to completed OpenSpec tasks absent at the anchor commit, and how does this frequency vary between active and archived changes?

**RQ2 — secondary, descriptive/preliminary**

How are sampled missing references with relative paths and extensions in M8 classified by the repository-history procedure, and how does this composition vary across repository popularity bands?

Accessibility/M9 is outside the short paper's RQs. Historical categories do not establish implementation failure; popularity is not maturity.
<!-- END FROZEN RESEARCH QUESTIONS -->

**Recorded:** 2026-11-15. **Status:** planning and curation; not a systematic review or proof of novelty. Manuscript delivery to the advisor: **2026-11-24**.

## 1. Origin and traceability

This document adapts selection and writing material supplied by Letícia, incorporating decisions discussed with Andrew. Organization and editorial review of this version were AI-assisted. This is not independent reading or human validation of the papers.

- Original source, preserved unchanged: `C:\Users\andre\Downloads\MSR 2027\Relacionados.md`.
- Source SHA-256 at import: `02ff60ded9b8051068fcb192b354777342fe6e4881637a95d980be0b5f5e9659`.
- Local CSVs and PDFs: `C:\Users\andre\Downloads\MSR 2027\Artigos`.
- Current results and limitations: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\short_paper_results.md`.
- Conditional/future M9: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m9_analysis_plan.md`.

Local paths document origin in the working environment; they do not replace portable bibliographic identifiers in the submission artifact. Third-party PDFs will not be added to Git by default. No commit/push authorized in this activity.

**Evidence states:** (1) candidate; (2) metadata checked; (3) abstract examined; (4) full text examined; (5) claim linked to page/section and reviewed. A PDF's presence does not automatically promote reading status. “Verified” markings in the original document report earlier checks, not automatic confirmation of every claim in this version.

## 2. Scope and positioning

- **RQ1:** use the frozen wording above; reference-level census interpretation.
- **RQ2:** use the frozen wording above; observed M8 categories and composition, descriptive/preliminary.
- **Accessibility:** exploratory; task-level implementation and validation outside the critical path.

The proposed contribution is empirical characterization of absent code paths associated with completed OpenSpec tasks (RQ1), complemented by history-procedure-assigned category composition in M8 (RQ2). The reproduction artifact supports these analyses; the pilot is instrument development, not classifier validation. No new human audit in this delivery; evaluation on new cases is future work without a promised size. Related work may be adjacent: an identical study is not required to justify comparison. Novelty still depends on pending reading.

Letícia's material relates the study to call directions about referenced-file existence and temporal implementation location. This justifies relevance, not equivalence: path categories do not fully measure semantic implementation, PR location or maturity. Reconfirm the call and record consultation date before submission.

### Mandatory language limits

- Reference, task and distinct file are not interchangeable units.
- An extracted association with a completed task does not establish an explicit semantic author declaration or a validated task-level M9 bridge.
- Path absence does not prove missing functionality; `never` means no addition detected in recovered history within the searched scope.
- Approximately 91% describes reference forms with extensions, not confirmed real files.
- Stars will be called popularity, not a validated maturity measure.
- Do not directly compare dead-URL proportions with anchor-file absence.
- Do not claim priority or dominance of a research line without sufficient search and evidence. “To our knowledge” does not replace such evidence.

## 3. Priority reading core

The **eight PDFs below were located on 2026-11-15**, directly in `C:\Users\andre\Downloads\MSR 2027\Artigos`. Their full texts were not examined during this import. Year, authors, version and identifiers must be checked in the paper itself and a primary source before generating final bibliography.

| Paper / search identifier | Proposed role | Outstanding evidence |
|---|---|---|
| Hill, *Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects: An Empirical Test of Spec-Driven Development Claims*; DOI `10.4230/LIPIcs.ESEM.2026.84` | Close study of specification artifacts and PR defects | Confirm 88.052 PRs/119 repositories, artifact definition and scope of observed absence of SDD-tool outputs; do not extrapolate to SDD effectiveness |
| *The EPIC Framework for Spec-Driven Development*; arXiv `2610.07534` | SDD artifact quality | Check authors, version, 114 repositories and ISO/IEC/IEEE 29148 use; do not treat as our gap measurement |
| Hata et al., *9.6 Million Links in Source Code Comments: Purpose, Evolution, and Decay* | Link-evolution/decay analogy | Check method, denominator and dead-link proportion scope; do not numerically compare with 10,3% |
| Borges and Valente, *What's in a GitHub Star? Understanding Repository Starring Practices in a Social Coding Platform* | Interpret stars and repository selection | Identify conclusions supporting popularity; do not attribute universal negative maturity validation to the paper |
| Rempel and Mäder, *Preventing Defects: The Impact of Requirements Traceability Completeness on Software Quality*; DOI `10.1109/TSE.2016.2622264` | Traceability completeness and quality | Check unit, data and design; do not equate completeness with file presence |
| Ghabi and Egyed, *Observations on the Connectedness between Requirements-to-Code Traces and Calling Relationships for Trace Validation*; DOI `10.1109/ASE.2011.6100087` | Existing-link validation | Distinguish semantic validity from target existence |
| Bird et al., *The Promises and Perils of Mining Git*; DOI `10.1109/MSR.2009.5069475` | Git-history interpretation limitations | Link each cited threat to evidence actually described in the paper |
| Kalliamvakou et al., *The Promises and Perils of Mining GitHub*; DOI `10.1145/2597073.2597074` | GitHub-data selection and interpretation | Distinguish platform limitations from Git-history limitations |

### Separate required reference: SpecMine

The original document lists Agarwal, Singhal, Breaux and Vasilescu, arXiv `2608.25202`, and Zenodo DOI `10.5281/zenodo.22102779`. **Check this metadata, the version/snapshot actually used and the required citation format before incorporating it into the manuscript.** Do not infer dataset version from PDF date or external planning.

## 4. Supporting and reserve literature

- **Traceability assessment:** Kuang et al., *Can method data dependencies support the assessment of traceability between requirements and source code?*, DOI `10.1002/smr.1736`; Delater and Paech; Egyed et al. Open before attributing specific methods or findings.
- **Issue–commit recovery:** select a few representatives from ReLink, RCLinker/FRLink and EALink/BTLink. Explain recovering a missing link versus checking an existing reference's target; do not assert the entire field addresses only one problem.
- **Link evolution:** Xiao et al., *18 Million Links in Commit Messages*, arXiv `2305.16591`; check authors, version and venue before citing.
- **Reproduction and MSR method:** Gonzalez-Barahona and Robles and reproduction candidates from CSVs; Ayala et al. on methodological characterization. Do not promote abstracts to full-text reading.
- **Additional SDD:** examine relevant Axis 4 candidates by title/DOI, not original-document line numbers. Prioritize directly useful evidence, not citation count.

There is no 16–22-reference target. Distant-domain work will be excluded with justification, not just journal name. Kuang remains reserve to avoid expanding the eight-paper core now.

## 5. Organization and cleanup protocol

### Preserved inputs

1. `C:\Users\andre\Downloads\MSR 2027\Artigos\Spec-Driven Development\Axis 4 — Spec-Driven Development.csv`.
2. `C:\Users\andre\Downloads\MSR 2027\Artigos\Mining\Axis 3 — Mining Software Repositories.csv`.
3. CSVs in `C:\Users\andre\Downloads\MSR 2027\Artigos\Traceability`.
4. PDFs in `C:\Users\andre\Downloads\MSR 2027\Artigos` and subfolders.

Earlier inspection found 82 records, 79 distinct nonempty DOI values and one record without DOI. `Source` contains titles. Recount on execution because files may change. `Abstract`/`Full Text` markings do not establish reading.

### Procedure

1. Inventory files/records, preserving source file/line and original values.
2. Assign stable paper ID; normalize DOI for comparison without deleting the original.
3. Group DOI duplicates and flag conflicts. Normalized title only suggests duplicates. Do not automatically merge preprint and published version.
4. Associate PDFs by title/metadata, marking uncertain matches.
5. Check metadata against primary sources and record source/date. Distinguish online publication from volume year.
6. Screen as `incluir-prioritario`, `incluir-apoio`, `reserva` or `excluir`, always with justification and thematic axis.
7. Read priority core and record question, data, unit, method, validation, relevant finding, limitations and difference from this study.
8. For every intended paper claim, record page/section and consulted version. If abstract only, limit the claim and mark `abstract-only`.
9. Generate BibTeX only with checked metadata; keep outstanding issues explicit.
10. Validate counts, IDs, origins, duplicates, BibTeX keys and in-text references.

Do not delete originals or automatically accept duplicates identified by external-outline line numbers: confirm by content and DOI.

### Planned products (not yet produced in this delivery)

Agreed curation location: `C:\Users\andre\Downloads\MSR 2027\Artigos\Curadoria`.

| Product | Minimum content |
|---|---|
| `literature_inventory.csv` | ID, origins, title, authors, original/normalized DOI, year, venue, version, PDF and reading state |
| `literature_duplicates.csv` | Group, associated records, criterion and decision |
| `literature_screening.csv` | ID, axis, priority, decision, justification, responsible person and date |
| `literature_evidence.csv` | ID, claim, page/section, relevant finding, limitation, responsible person and date |
| `references_verified.bib` | Checked bibliographic metadata |
| `search_log.csv` | Database, query, date, scope and candidate decision |
| `literature_summary.md` | Counts, selection, evidence gaps and outstanding issues |

When integrating the manuscript, incorporate textual products needed for traceability into the repository, with origin and version. Final location of versionable products will be fixed before generation; this document does not present them as existing. Avoid a final package dependent only on Downloads paths.

## 6. Bounded supplementary searches

Record queries and dates in ScienceDirect and, as needed, ACM, IEEE, arXiv and reference searches. Do not restrict retrieval to one database's publisher.

Candidate queries, to adapt to database syntax:

- `("task list" OR checklist) AND (completion OR "marked as done") AND GitHub`
- `specification AND implementation AND (drift OR conformance) AND repository`
- `"code comment" AND inconsistency AND empirical`
- `"pull request" AND description AND "code changes" AND agent`
- `traceability AND (decay OR stale OR evolution)`

Code–comment work remains unexplored. Search is directed, not systematic. Do not conclude literature is absent merely because no query returns an identical study.

## 7. Integration draft — provisional, not citation-ready

Keys below are placeholders; no final BibTeX is associated in this delivery. Every claim must pass through the evidence matrix before incorporation. The text avoids repeating external-outline counts and generalizations as confirmed.

> **Related work.** Research on specification-driven development examines specification artifacts and their relationship to development outcomes [hill, epic]. SpecMine provides the corpus used in our study [specmine]. We focus on the presence of extracted code references at anchor commits and on procedure-assigned history categories, rather than defect outcomes or semantic implementation completeness.
>
> Requirements-to-code traceability research investigates link validity and completeness [ghabi, rempel], while issue–commit research also addresses recovery of missing links [recovery-selected]. Our measurement concerns an explicit extracted reference and the recorded presence of its target, not whether the target implements the requirement correctly.
>
> Studies of links in code comments provide an adjacent perspective on link evolution and decay [hata]. Their URL-based measurements are not directly comparable to file absence at a repository snapshot. Repository mining also requires care when interpreting Git histories and GitHub observations [bird, kalliamvakou]. We describe star bands as popularity groups, not as validated measures of repository maturity [borges].

Hill will not support “SDD does not work”; Hata will not provide a numerical 10,3% benchmark; Borges will not justify universal stars/quality equivalence. Remove or rewrite any sentence unsupported by reading.

## 8. Submission and space use

Current planning provides four content pages and one reference page, IEEE template, double-anonymous review, ethics before conclusion, dataset citation and version disclosure. **Reconfirm rules, template and artifact requirements in the official call before submission**, recording source/date. The external report of mandatory Zenodo will not be treated as a confirmed rule here.

Related work will be brief, without a rigid 0,3-page target. Comparative evidence takes priority over reference accumulation. The two selected figures remain; curation does not open a new results line.

## 9. Responsibilities and schedule through 24/11

| Deadline | Activity | Responsibility / criterion |
|---|---|---|
| 15–16/11 | Integrate outline, inventory PDFs, fix core | Assisted preparation; Andrew's scientific decisions; do not confuse inventory with reading |
| 17/11 | Screening, priority reading, directed searches | Andrew/Letícia as available; organizational assistance; record evidence |
| 18–19/11 | Complete evidence/metadata; review contrast | Prioritize eight papers and page/section-linked claims; additional reading conditional |
| 20–21/11 | Integrate text and bibliography | Supported claims only; complete version by 21/11 |
| 22–23/11 | Check citations, anonymization, space, traceability | No broad new search or analysis |
| 24/11 | Deliver complete version to advisor | Make outstanding issues explicit, if any |

No new human audit in this delivery; Andrew and Letícia's availability should go toward reading/manuscript review as agreed. AI preparation will not be presented as independent human reading. M9 and spec-size analysis are not dependencies of this stage.

## 10. Decision history and outstanding issues

### 2026-11-15 — revised import

- Letícia's material incorporated with origin/hash; original preserved.
- Eight PDFs located; full texts not read in this activity.
- Eight-paper core includes Borges; Kuang moved to reserve. SpecMine remains required, separate.
- Removed literal equivalence with call directions, reference-count target and suggestion that size analysis is automatically cheap.
- Replaced novelty and semantic task-level-link claims with bounded positioning.
- Draft rewritten as provisional; planned curation products distinguished from existing ones.

### Next actions

- Execute inventory/deduplication and select versionable location for products needed by the paper.
- Read eight papers and fill evidence, without promoting PDF availability to completed reading.
- Check metadata and the SpecMine version actually used.
- Check pending adjacent topics, including code–comment inconsistency.
- Review draft with Andrew and Letícia and integrate into manuscript.
