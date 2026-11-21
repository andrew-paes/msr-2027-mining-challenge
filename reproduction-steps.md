# Passos de reprodução: registro da pesquisa

## Escopo da reprodução

O artigo e seus arquivos de edição e compilação não integram este repositório nem são necessários para reproduzir as análises. As instruções abaixo se restringem aos dados, scripts, resultados e registros metodológicos do repositório.

## Piloto M8: revisão técnica e fechamento delimitado — 15/11/2026

Raiz de todos os caminhos relativos desta seção: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`. Registro canônico: `docs/m8_audit_pilot_review.md`; protocolo: `docs/m8_audit_pilot.md` (revisão operacional 1.2 congelada). Parecer v2 e manifestações/retificações em `docs/m8_pilot_parecer_tecnico_v2.md` e `docs/m8_pilot_adjudicacao.md`. Piloto encerrado como desenvolvimento do instrumento; sem nova auditoria humana nesta entrega.

1. Preservar os formulários entregues em `data/m8_audit_pilot_v2/{Andrew,Leticia}/respostas_{Andrew,Leticia}.csv`, os snapshots e as saídas históricas. Não regenerar pacotes distribuídos.
2. Executar o verificador abaixo. Ele decodifica os blocos JSON iniciais, pareia comandos por ocorrência, compara retorno/timeout/stdout/stderr, confere formulários/IDs/tempos e calcula hashes. Não lê manifestos com etiquetas e não cria rótulos humanos. Todos os resultados compartilhados coincidiram; a coleta inicial inclui um clone adicional por caso. A fonte efetivamente consultada por Andrew não foi inferida da numeração.
3. Preservar a retificação confirmada de preenchimento de Letícia em 15/11/2026, não 16/11, sem alterar timestamps originais ou inventar UTC. Primeira versão/numeração confirmada para ambos; ausência de conhecimento prévio específico, acesso às etiquetas, consulta recíproca e IA no preenchimento original declarada por ambos, conforme transmissão pelo responsável pelo estudo.
4. Consultar as manifestações recebidas sobre o parecer v2, com data declarada de 15/11/2026: P06/P07 adjudicados como `deleted_before_anchor`. As transcrições originais e as confirmações posteriores ficam separadas, inclusive a assistência apenas posterior para gramática, formatação e coerência textual. Não solicitar nova confirmação dos mesmos itens.
5. Usar a revisão operacional 1.2 para documentar as regras desenvolvidas: renomeação de entrada não prevalece sobre exclusão posterior explicativa sem conflito; remoção na âncora integra a definição inclusiva. P03 continua não determinável. Não calcular precisão/kappa/IC do piloto, nem aplicar essas regras retroativamente às saídas automáticas.
6. Seguir o escopo aprovado: RQ1 central e RQ2 descritiva das categorias atribuídas pelo procedimento, sem nova auditoria humana ou sorteio de 80 casos. Continuar redação e bibliografia, sem M9 ou mudança de RQs. Eventual validação em casos novos é trabalho futuro com plano próprio.

Executar na raiz absoluta acima:

```powershell
python -B check_m8_pilot_review.py
python -B -m unittest test_m8_pilot_review test_m8_audit_pilot test_research_questions -v
python -B check_research_questions.py
git diff --check
```

O diagnóstico preservado é `data/m8_audit_pilot_review_20261115.json`, da etapa técnica anterior às manifestações. Para reproduzir sem gravar, comparar o JSON impresso com esse arquivo (inclui hashes). Para uma cópia nova usar `--output` com caminho absoluto novo; sobrescrita é recusada. A execução é offline, sem clone/classificação e sem alteração de formulários. Testes verificam reconciliação e preservação, não correção dos julgamentos. A adjudicação concluída está no documento separado, não no diagnóstico JSON.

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

> Companion: `reasoning.md` explains the line of reasoning: the *why* behind each milestone (M0–M8), with the charts and the decisions. Each **M#** section below is the *how* (the recipe) of the same-numbered milestone in `reasoning.md`.

This document is written like a recipe: first the ingredients (the data sources, tools, and access I needed, and why each one was necessary), then the method (the concrete steps I performed, in order). Each step is told in prose and is followed by a bullet list of the data source, the commands, and the output, so that another person can reproduce the analysis and regenerate every result. The installation and configuration commands live in the README; the scripts live in this repository.

The project explored **GitSkills** (agent skills) and **SpecMine** (spec-driven development), then scoped traceability to SpecMine/OpenSpec because the available fields support measuring reference presence at the anchor for tasks marked complete. This does not measure whether functionality was implemented or establish novelty. GitSkills is out of scope here; the historical milestones below concern SpecMine.

## Estado vigente e leitura dos registros

Em 15/11/2026, o short usa RQ1 censitária por referência e RQ2 histórica descritiva/preliminar, com duas figuras, sem nova auditoria humana. Piloto encerrado como desenvolvimento do instrumento. Acessibilidade/M9 é frente separada, não resultado do short. As seções Method e resultados M8 abaixo são registros históricos de execução: linguagem antiga de arquivos reais, implementação comprovada ou maturidade não é conclusão vigente. Consultar o rascunho de resultados e o contrato de RQs para unidades e limites. Não recalcular rótulos ou classificação histórica silenciosamente.

### Verificação atual sem modificar resultados

Na raiz absoluta acima, executar `python -B check_research_questions.py`, `python -B check_charts.py` e `python -B -m unittest test_chart_paper_gap test_m8_sample_coverage test_m8_pilot_review test_m8_audit_pilot test_research_questions -v`. Esses comandos não requerem clonagem/classificação. A tabela de cobertura é derivada dos CSVs preservados, não de nova coleta.

**Consolidação executada em 15/11/2026:** aberturas de reasoning/README, contrato de escopo, cronograma bibliográfico e separação de M9 sincronizados; `C:\Users\andre\Downloads\MSR 2027\Historinha.md` e `C:\Users\andre\Downloads\MSR 2027\Arco.md` atualizados. Originais externos e hashes de nove entradas preservados em `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\document_alignment_20261115`. Os externos não aparecem no git diff do repositório. Duas figuras regeneradas apenas editorialmente e inspecionadas; tabela de cobertura gerada e testada. Passaram 14 testes, 189 checagens de gráficos e verificação das RQs; hashes das fontes e 30 insumos do diagnóstico técnico conferidos. Sem clonagem, reclassificação, nova avaliação humana ou commit/push. Leitura integral dos artigos, regras oficiais de submissão e legibilidade no tamanho diagramado permanecem pendentes; a revisão local não comprova novidade.

### Regeneração editorial a partir de fontes preservadas

Executar apenas `python -B chart_paper_gap.py`, `python -B chart_by_bucket.py` e `python -B m8_sample_coverage.py` quando for necessário atualizar os derivados. Os dois primeiros escrevem imagens (o primeiro também escreve a tabela do censo); o terceiro escreve a tabela de cobertura CSV/Markdown. Conferir hashes das fontes antes/depois. Não usar `make charts` para esta finalidade: ele também executa extração e classificação mutável.

## Reproduce the milestones (command checklist)

**Reexecução histórica completa, não checklist obrigatório do short.** As etapas M6/M9 são exploração separada; `make charts` e `clone_classify.py` podem acessar rede e substituir classificações. Para a entrega atual, usar os comandos focados acima.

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

**Registro histórico, interpretações substituídas.** Expressões abaixo como “genuinely absent”, “never written”, “maturity” ou estimativa populacional não são conclusões vigentes. RQ2 descreve etiquetas automáticas não ponderadas; definições e números atuais estão em `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\short_paper_results.md`. O piloto automático inicial de três repositórios não é o piloto humano de sete casos.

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

## M9: validação prospectiva do vocabulário, antes da análise de rastreabilidade

Esta seção corresponde à seção M9 de validação em `reasoning.md`. O desenho e a regra de decisão foram escritos antes da rotulagem humana. O livro de códigos em inglês está em `docs/accessibility_codebook.md`; ele ancora as oito categorias nos quatro princípios do WCAG 2.2 e registra as fontes primárias, incluindo Bi et al. (TOSEM 2022), a referência que substituiu o PDF duplicado. Os artigos contextualizam o construto, mas não validam empiricamente as regexes existentes.

### Dados, escopo e comandos

Diretório de trabalho: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`.

Entradas: o CSV existente `data/accessibility_requirements.csv` e o conteúdo bruto `specs.jsonl`, no caminho configurado por `SPECMINE_SPECS_JSONL` ou no padrão de `extract_accessibility.py`. Não é necessário regenerar o CSV nem alterar o extrator. Não há dependências novas.

```powershell
Set-Location -LiteralPath 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge'
python -B -m unittest test_m9_validation -v
python -B m9_vocab_sample.py
python -B m9_recall_sample.py
# Somente depois da rotulagem humana completa:
python -B m9_analysis.py
```

O padrão é `--tool openspec`. Para calibração complementar de todas as ferramentas, usar `--tool all` **nos dois sorteadores** e caminhos de saída diferentes com `--output`; executar o analisador com `--positive` e `--negative` correspondentes. Esse complemento não amplia o escopo OpenSpec da pergunta de rastreabilidade. A amostra negativa é estratificada por ferramenta quando há mais de uma; em OpenSpec ferramenta é constante. `--size` controla o alvo (100 e 200 por padrão), e mínimos de cobertura podem aumentar o tamanho efetivo.

Saídas: `data/m9_vocab_sample.csv`, `data/m9_recall_sample.csv` e manifestos `.json` homônimos com semente 42, tamanhos, estratos, hashes dos insumos e digest dos campos não humanos. Os arquivos existentes são protegidos contra sobrescrita, mesmo sem rótulos; para um novo experimento usar novos caminhos, sem apagar a rodada anterior. O JSONL é lido em streaming; a amostra negativa usa reservoir sampling, retendo no máximo o alvo por ferramenta antes da subamostragem final. Linhas de detecção e texto bruto devem concordar; discrepâncias ou specs repetidas bloqueiam a geração.

### Rotulagem humana

1. Ler o codebook antes de abrir as amostras para rotular.
2. Preencher `label` com `0` ou `1` e `comment` quando necessário. Para todo `1`, preencher `human_categories` com uma ou mais das oito categorias, separadas por `;`; para `0`, deixar categorias humanas vazias. Não alterar texto, identificadores, categorias detectadas, pesos ou outros campos de máquina.
3. Opcionalmente, um segundo avaliador independente preenche `label_2` e `comment_2`. Medir concordância e kappa antes da adjudicação; critério do projeto κ≥0,7. Arquivar os julgamentos iniciais. Se houver adjudicação, guardar outra cópia; o kappa após substituir os rótulos iniciais não é a confiabilidade original.
4. Executar `m9_analysis.py` apenas depois de concluir a rodada. Campos `label` ausentes/inválidos, categorias humanas inconsistentes e alterações nos campos congelados bloqueiam a análise. A ausência completa do segundo avaliador é permitida, mas não autoriza afirmar confiabilidade interavaliadores. Uma segunda coluna parcialmente rotulada bloqueia a análise.

Não filtrar por `verifiable`: a regra `shall`/`must` ou limiar é exclusiva do M6. Detecção reproduz o pré-filtro e as oito categorias existentes, preservando as exclusões de `accessible` isolado, Ada/ADA ambíguos e `caption`/`transcript` soltos. O rótulo humano depende do significado do requisito, não da presença de modal ou de termo da regex.

### Denominadores, intervalos e decisão

A precisão geral pondera cada estrato pela quantidade de linhas detectadas na população. Os estratos de precisão são conjuntos completos de categorias por ferramenta, portanto disjuntos, com ao menos três exemplos por categoria quando disponíveis. A deduplicação é por spec/linha, não por texto. As proporções por categoria se sobrepõem.

Na amostra negativa, o denominador é a quantidade de linhas não vazias não detectadas nas specs elegíveis, incluindo títulos, prosa, tabelas e código. A proporção de `1` nessa amostra estima falsos negativos entre negativos, não revocação. O analisador estima `TP = Σ N_positivo,h × precisão_h` e `FN = Σ N_negativo,j × proporção_positiva_humana_j`, e calcula `TP/(TP+FN)`. A revocação por categoria usa as categorias humanas, inclusive termos não detectados.

As proporções binomiais por estrato recebem Wilson 95%. Para agregados ponderados e revocação, os limites são propagados monotonicamente a partir de Wilson com ajuste Bonferroni entre estratos. Não se aplica Wilson a contagens estimadas. Os envelopes aproximados de 95% são específicos de cada relatório, não simultâneos entre todas as categorias, sem ajuste por dependência em spec/repositório ou correção de população finita (estratos inteiramente enumerados são exatos). A precisão bruta da amostra e seu Wilson por categoria aparecem apenas como diagnósticos não ponderados, sem substituir a estimativa populacional. Zero falsos negativos observados não prova revocação perfeita.

Regra fixada no código antes da rotulagem, aplicada à precisão ponderada sem arredondamento: **≥80% seguir; ≥60% e <80% apertar categorias piores e re-sortear; <60% repensar**. O denominador é o total de linhas detectadas do universo auditado. O script imprime a recomendação, sem modificar o vocabulário. Não há limiar de aprovação de revocação previamente definido. O resultado por precisão não autoriza ainda o M9 em tarefas. Esta validação envolve amostragem humana e não introduz p-valores nas análises censitárias.

### Limitações obrigatórias para validação acadêmica

**Revocação condicional, não global:** a amostra negativa inclui apenas specs com pelo menos uma detecção prévia. Specs inteiramente ignoradas pelo vocabulário têm probabilidade zero de entrar na auditoria, mesmo quando contêm requisitos de acessibilidade não cobertos. Portanto, os resultados não estimam a revocação global do corpus.

**Ponte com `never`:** a validação não estima diretamente falsos negativos de exposição por repositório nem a direção/magnitude do viés na associação. Não é permitido concluir que a diferença observada seja conservadora apenas com essa auditoria. É necessária uma validação adicional de specs sem detecção e da agregação por repositório. A unidade desta entrega é linha de spec, não tarefa; a validação de tarefas ainda será necessária.

Nenhuma associação do 9.4 é executada por esses scripts. O registro completo `docs/m9_analysis_plan.md` deverá ser fixado e commitado antes daquela análise. A renumeração M8/M10 e a migração da ponte continuam pendentes em uma entrega separada. As seções históricas dos marcos anteriores foram preservadas, sem reinterpretar resultados antigos como validação do vocabulário.

### Registro da execução de preparação em 14/11/2026

- Testes: 11 passaram em `python -B -m unittest test_m9_validation -v`, usando somente dados sintéticos.
- Precisão: 100 linhas sorteadas de 31.792 linhas OpenSpec detectadas, em 43 estratos disjuntos. Cobertura de categorias na amostra (sobrepostas, portanto não somáveis): assistive_technology 51, compliance 35, general 39, interaction 33, media 1, motor_cognitive 11, semantic 28, visual 17. O universo de `media` contém somente uma linha nesse recorte, toda incluída.
- Revocação: 200 linhas sorteadas de 933.522 linhas negativas elegíveis, nas 9.173 specs OpenSpec com pelo menos uma detecção; uma ferramenta, portanto um estrato negativo.
- Integridade na preparação: campos humanos então vazios, chaves sem sobreposição entre amostras, correspondência com o detector e digests dos dois manifestos conferidos. `extract_accessibility.py` sem alterações.
- Reprodução: os dois sorteadores foram repetidos com `--output` em diretório temporário; os CSVs foram idênticos aos originais por SHA-256.
- Bloqueio esperado na preparação, antes da aplicação dos rótulos: `python -B m9_analysis.py` terminou com código 2, informando 100/100 rótulos de precisão pendentes. Nenhuma precisão, revocação ou decisão de aprovação foi calculada para os dados reais.
- `git diff --check` passou. Nenhum commit foi criado automaticamente.

### Rodada 1 rotulada: reprodução, resultado e decisão de revisão

Os rótulos foram fornecidos pelo pesquisador e aplicados preservando os campos de máquina. A precisão teve 100 chaves explicitamente julgadas; na amostra negativa, quatro positivos foram informados e as outras 196 linhas receberam `0` por instrução expressa. Não houve segundo codificador. `data/m9_user_labels_provenance.json` registra a origem e os hashes; `data/m9_labels_before_user` contém os CSVs anteriores à rotulagem. O script auxiliar de aplicação foi removido a pedido do pesquisador; o hash histórico não implica disponibilidade atual desse script.

Para reproduzir o resultado fechado, executar `python -B m9_analysis.py` com os CSVs originais rotulados. A saída integral foi salva em `data/m9_round1_analysis.txt`. O comando `python -B -m unittest test_m9_validation -v` verifica o código com dados sintéticos, sem modificar julgamentos humanos.

Resultado: precisão ponderada **54,00%** (17.168,30 TP estimados / 31.792 linhas detectadas; limites aproximados propagados 14,22% a 88,31%). Revocação condicional **47,90%** (TP / [TP + FN], com FN estimados de 18.670,44; limites 5,47% a 86,89%). As proporções amostrais são 78/100 e 4/200, respectivamente, mas não substituem os estimadores definidos. O veredito fixado é **repensar**, sem mudar a regra após observar os resultados.

**Relato do avaliador:** após os resultados, o pesquisador explicou que aplicou conservadoramente a regra 6 (dúvida não resolvida recebe `0`), apesar de a regra 2 admitir testes e prosa substantiva sem `shall`/`must`. Na sua leitura, seis negativos são erros claros e 16 são limítrofes, vários provavelmente positivos; ele considera provável que esse conservadorismo tenha reduzido a estimativa abaixo da precisão real. Seu diagnóstico separa seis homônimos/incidentais/erros de sentido (A), seis testes/precondições (B), cinco headings que evidenciam a questão linha versus bloco (C) e cinco casos contextuais (D). Também sugere avaliar contexto para `role=` e NVDA, sem implementar mudanças antes da revisão. A justificativa em primeira pessoa e os detalhes das 22 linhas estão em `docs/m9_round1_review.md`, referenciado pela análise M9 e pelo log de decisões de `reasoning.md`.

**Status metodológico:** o relato é atribuído ao avaliador, não apresentado como adjudicação já realizada ou nova precisão calculada. Manter os seis erros como sua avaliação declarada, sem transformar os outros 16 em positivos automaticamente. Contagens sem pesos não determinam a variação da precisão ponderada; headings podem permanecer negativos sob a unidade linha. Preservar ambos os níveis de registro na revisão futura.

Próxima etapa: recuperar contexto do mesmo JSONL e conferir texto/chave; criar artefato separado com julgamento original, contexto consultado, proposta revisada, categorias, justificativa, avaliador, data e decisão humana. Não sobrescrever originais nem transformar automaticamente testes/headings em positivos. Rever coerentemente a política de codificação, não só corrigir negativos selecionados. Linha e bloco devem ter avaliações distintas; mudança de unidade exige novas fronteiras e denominadores. As 300 linhas atuais serão diagnóstico/desenvolvimento, e uma versão revisada terá nova amostra de validação após congelamento das definições.

O commit preparado é posterior à rotulagem: documenta a rodada e a decisão de revisão, não constitui pré-registro retroativo. A análise do 9.4 continua bloqueada, a revocação não é global, e não há conclusão de que a ponte seja conservadora. Nenhum rótulo foi adjudicado nesta atualização documental.

### Pacote bilateral de revisão contextual: execução e reprodução

Esta seção é a receita da preparação bilateral descrita na análise M9 de `reasoning.md`. Não repete a tabela dos 22 casos, mantida em `docs/m9_round1_review.md`.

**Entradas:** `data/m9_vocab_sample.csv` e seu manifesto; a tabela A–D em `docs/m9_round1_review.md`; o JSONL configurado por `extract_accessibility.SPECS_JSONL`, respeitando `SPECMINE_SPECS_JSONL`. O padrão local termina em `specs.jsonl\specs.jsonl`. Os CSVs da rodada 1 não são modificados.

```powershell
Set-Location -LiteralPath 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge'
python -B -m unittest test_m9_validation test_m9_review_context -v
python -B m9_review_context.py
```

**Procedimento:** validar os julgamentos e campos congelados usando `read_labeled()`; exigir igualdade entre chaves negativas e grupos A–D; ordenar positivos por chave; selecionar aleatoriamente para cobertura das categorias disponíveis na ordem fixada e completar até 20, com semente 42. Uma linha multicategoria pode cobrir várias categorias. Os negativos entram todos. Não há seleção subjetiva de limítrofes nem estimador de duas fases. Para positivos, a probabilidade individual fica vazia; `review_selection_fraction` registra apenas a fração 20/78. Para negativos, a inclusão é um dentro dos negativos da rodada 1, não na população do corpus.

**Contexto:** ler o JSONL completo em streaming para calcular SHA-256 e rejeitar specs selecionadas duplicadas ou ausentes. Conferir repositório, caminho, ferramenta, número da linha e texto. Extrair ±3 linhas, incluindo linhas vazias e respeitando limites do documento. O parser de headings usa uma pilha de ancestrais ATX/Setext, ignora blocos cercados de código e separa heading amostrado do pai. Não é parser CommonMark completo: headings em listas, blockquotes e código indentado não são interpretados como seções. A extração não delimita automaticamente um bloco de requisito; registrar eventual ampliação manual em `review_justification`.

**Saídas:** `data/m9_review_context.csv`, `.md` e `.json`. O CSV contém chaves/localização, texto, categorias detectadas, contexto numerado e limites, heading pai/caminho, heading da linha, julgamento/categorias/comentário originais, grupo, motivo de seleção, fração e status da probabilidade. Permanecem vazios `revised_label`, `revised_categories`, `review_justification`, `reviewer`, `line_vs_block_decision`, `review_date` e `review_codebook_version`. O Markdown em português é cópia de leitura; registrar a revisão no CSV. O manifesto guarda seleção, semente, hashes dos insumos, conteúdo consultado por item no CSV e hashes das saídas CSV/Markdown. Seus hashes de saída descrevem o pacote inicial; edições humanas posteriores devem ser arquivadas separadamente. Arquivos existentes são protegidos contra sobrescrita. Usar `--output-prefix` diferente para reproduzir; `--positive-size`, `--window`, `--source`, `--jsonl` e `--groups` permitem entradas explícitas.

**Execução verificada:** 22 negativos e 20 positivos, em 41 specs. Cobertura detectada nos positivos (categorias sobrepostas, não somáveis): compliance 9/20, visual 4/20, assistive_technology 11/20, general 8/20, interaction 7/20, semantic 6/20, motor_cognitive 2/20 e media 1/20. Os 19 testes sintéticos passaram. A consistência das linhas e a proteção de sobrescrita foram testadas; a repetição em diretório temporário produziu CSV e Markdown idênticos por SHA-256. Os hashes dos dois CSVs rotulados originais permanecem iguais aos da proveniência; os campos de revisão estão vazios. O manifesto foi atualizado com o hash final do documento de grupos, após conferir a reprodução idêntica das saídas, sem alterar campos humanos. Esses números descrevem seleção, não precisão ou mudança de julgamento. Nenhum gráfico foi necessário.

**Uso humano:** revisar linha sob o codebook v1 separadamente da interpretação do contexto/bloco. Grupos e rótulos originais são visíveis, portanto não se trata de julgamento cego. Não recalcular precisão substituindo apenas os 42 itens; revisar os 100 ou especificar probabilidades e estimador adequados. A avaliação da revocação continua separada e condicional. Não há novos rótulos ou autorização para o 9.4.

### Aplicação do rascunho de revisão e auditoria de proveniência

Foi executado Python inline, sem criar script auxiliar persistente. A leitura usou strings e células vazias preservadas. As 42 chaves foram conferidas antes da gravação; apenas as sete colunas de revisão foram preenchidas, inicialmente com `reviewer=ai-draft`. O pesquisador depois trocou a identificação para `Andrew`. `review_codebook_version=1.0` e `review_date=2026-11-14` registra a data local de aplicação, sem afirmar que essa foi a data original de avaliação. Há um único revisor identificado, não independente; não há segunda avaliação pelo agente nem kappa intercodificador aplicável.

Antes da gravação, o pacote inicial CSV/Markdown/JSON foi copiado para `data/m9_review_before_draft`. O manifesto inicial permanece congelado: seu hash CSV deve ser comparado ao CSV arquivado, não ao CSV agora preenchido. `data/m9_review_draft_provenance.json` registra hashes antes/depois, origem e resumo. O Markdown continua cópia inicial de leitura, sem rótulos revisados; o CSV é o artefato preenchido. Não houve exclusão de indicação de IA nem alteração dos CSVs rotulados da rodada 1.

A contagem dos campos fornecidos é: um flip `0→1`, zero `1→0`, 11 itens `block` no total; destes, dez são negativos originais e um positivo original. Nove é exclusivamente o número de negativos mantidos em `0` com `block`. Os totais foram conferidos, não ajustados para coincidir com o resumo solicitado. A interpretação e os limites estão na análise M9 de `reasoning.md`.

A inspeção de autoria encontrou campos de revisão inicialmente vazios e nenhuma marca explícita de IA nos comentários de `m9_vocab_sample.csv` e `m9_recall_sample.csv`. Essa inspeção textual não é detector de autoria e não prova ausência de assistência por IA. A proveniência original declara julgamentos fornecidos pelo pesquisador, sem segunda avaliação. A identificação `Andrew` da revisão contextual é explícita, e a origem inicial `ai-draft` permanece no histórico. A reconciliação posterior atualizou `after_csv_sha256` para o CSV atual, preservou o hash anterior no campo `history` e registrou `review_design=single reviewer, not independent`, um revisor e kappa não aplicável. Nenhum julgamento ou CSV da rodada 1 foi alterado por essa reconciliação.

### Definição v2: estado draft e gates de congelamento

Foi criado `docs/m9_v2_definition.md`, em inglês, versão **2.0-draft, não congelada**. Ele é a fonte das regras propostas de fronteira de blocos e desambiguação; a motivação e as ressalvas analíticas ficam na análise M9 de `reasoning.md`. Não há nova amostra, segmentador implementado, alteração de regexes ou medição de desempenho v2 nesta etapa.

O documento separa bloco de codificação/amostragem e referência atribuída a tarefa, e exige resolver a gramática estrutural e a atribuição às tarefas antes de aprovar a definição. Depois será necessário implementar/testar no material de desenvolvimento, congelar parser/detector e registrar um plano amostral separado antes de sortear/rotular novos blocos. As 300 linhas e contextos usados no desenvolvimento não serão reutilizados como validação independente. O registro é posterior aos resultados v1, sem pré-registro retroativo.

Validação desta entrega: conferir o hash atual do CSV contextual contra a proveniência corrigida e a presença do hash anterior no histórico; conferir os hashes dos dois CSVs rotulados originais; verificar a identidade dos campos de máquina entre o pacote inicial e o preenchido; executar `python -B -m unittest test_m9_validation test_m9_review_context -v` e `git diff --check`. Não há comando de sorteio v2 nesta etapa porque o desenho amostral ainda não existe. Não foi necessário gráfico. Nenhum commit ou push é criado automaticamente por essa documentação.

### Segmentação v2 implementada em desenvolvimento (2.0-draft.1)

Esta etapa sucede o registro acima, que descrevia o estado anterior à implementação. Foram criados `m9_block_segmentation.py` e `test_m9_block_segmentation.py`; a gramática executável e suas limitações estão em `docs/m9_v2_definition.md`. Não foi alterado o extrator v1 nem implementado um classificador de acessibilidade em blocos.

No PowerShell, a partir da raiz absoluta do repositório:

```powershell
Set-Location -LiteralPath 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge'
python -B -m unittest test_m9_block_segmentation test_m9_validation test_m9_review_context -q
python -B 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m9_block_segmentation.py' --validate
git diff --check
```

O comando usa o `SPECS_JSONL` configurado no extrator existente e `data/m9_review_context.csv` apenas para selecionar as 41 specs de desenvolvimento e verificar metadados, conteúdo e linhas. A fonte é percorrida integralmente para hash e detecção de specs selecionadas duplicadas; não há sorteio. `--source`, `--selection` e `--output-prefix` aceitam caminhos explícitos. A escrita recusa sobrescrever qualquer componente: para repetir, indicar outro prefixo absoluto, sem apagar o pacote anterior. Falhas de integridade retornam código não zero; diagnósticos de estruturas não suportadas são preservados no JSONL, sem serem tratados como cobertura semântica aprovada.

Artefatos efetivamente gerados: `data/m9_blocks_development.jsonl` (partições, corpos exatos, contexto e diagnósticos) e `data/m9_blocks_development.json` (hashes, versão do parser/script, contagens e mapeamento dos 42 itens). A execução final verificou 8.657 linhas/41 specs, 2.766 registros primários e 88 diagnósticos; os 37 testes passaram. A primeira tentativa não gravou artefatos e identificou a tabela de obsidian com cabeçalho separado por linha vazia; a extensão genérica foi adicionada com teste e diagnóstico antes da execução final. Esse histórico é desenvolvimento, não validação independente.

Foi adicionada a tabela de inspeção `docs/m9_blocks_development.md`: L449 é `[449,449]`, com cabeçalho como contexto, sem L451/L452. Não há gráfico de precisão/recall; uma tabela de fronteiras é suficiente para o revisor nesta fase. V2 permanece **draft, não congelada**, sem nova amostra, reestimativa ou autorização do 9.4. Restam revisão da gramática/limitações, atribuição às tarefas, classificador contextual e plano amostral prospectivo. Não houve commit/push.

## Key findings

The OpenSpec census has 34,227 absent references among 332,168 completed references with an anchor (10.3%, including 119 ambiguous states in the denominator); another 8,746 completed references have no anchor. Active and archived rates are 17.7% and 9.0%. The path taxonomy places 31,125 absent references (approximately 91%) in relative-path-with-extension or bare-filename-with-extension categories; this is syntax, not verified existence or resolver validity. The short-paper draft in `docs/short_paper_results.md` distinguishes this census from the preliminary history sample and multi-tool lexical counts.

The history procedure assigned 707/1,298 references to `never`, 383 to `deleted_before_anchor`, 120 to `created_later`, 53 to `renamed`, and 35 to `other`. These unweighted counts cover relative paths in 137 sampled repositories, not all missing references. They are not proof of implementation status; star bands describe popularity. Accessibility comparisons are exploratory and do not answer the task-level hypothesis.

## Open questions

It is still unclear whether accessibility requirements are concentrated in UI frameworks or spread across domains.

- Validate the task-level accessibility exposure and reference bridge before the M9 comparison.
- Audit history classification, Git failures, date-versus-ancestry rules and nonresponse; extend resolution to bare filenames.
- Reconstruct star-band/language inclusion probabilities before population estimation. Study lifecycle and popularity jointly without assuming causality.

## Short paper e protocolo M9 — execução registrada em 2026-11-15

### Seleção atualizada: duas figuras

A verificação desta atualização passou 39 testes unitários, 189 checagens de gráficos e o teste headless do dashboard (10 abas, 14 tabelas, 15 alt texts), com apenas o aviso esperado do Streamlit. A inspeção visual identificou e corrigiu a legenda herdada “never committed” para “no addition detected” nesta figura e encurtou o eixo vertical. Sem alteração de dados/classificações ou commit/push.

O short usa `data/chart_paper_gap.png` (Figura 1, censo) e `data/chart_by_bucket.png` (Figura 2, amostra descritiva/preliminar). A segunda foi reutilizada, sem nova figura, classificação ou amostragem. Regenerar somente essa imagem com `python -B chart_by_bucket.py`; conferir com `python -B check_charts.py`, `python -B test_app.py` e `git diff --check`. O insumo permanece `data/classification_results.csv`. Título, subtítulo, nota, docstring e alt text foram ajustados para categorias do procedimento e popularidade; o limiar correto de rótulos é ≥8%. A nota anterior de “censo” em 100+ foi retirada: seleção integral do frame não elimina não resposta. Os trechos históricos de maturidade/não implementação não representam a interpretação vigente.

Os documentos `docs/m9_analysis_plan.md` e `docs/short_paper_results.md` separam as decisões task-level futuras dos resultados históricos por referência. A figura compacta usa somente `openspec_code_refs.parquet`, no diretório resolvido por `db.SPECMINE_DATA`; não requer clonagem nem nova extração lexical.

Executar na raiz do projeto (`C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`):

```powershell
python -B chart_paper_gap.py
python -B -m unittest test_chart_paper_gap test_m9_block_segmentation test_m9_validation test_m9_review_context -q
python -B check_charts.py
python -B test_app.py
git diff --check
```

Saídas: `data/chart_paper_gap.png` e `data/chart_paper_gap.csv` (auditoria por papel, total, ausentes, ambíguas e taxa). Os números são calculados do Parquet; o denominador inclui estados ambíguos, o total inclui o residual e a figura exclui refs sem âncora. Texto alternativo em `data/chart_alttext.json`, dependência em `chart_utils.py`, geração em `Makefile`; a galeria Discovery exibe a figura sem adicionar nova tabela às 14 existentes. O CSV separado é o suporte numérico da figura do paper.

A auditoria local reproduziu 34.227/332.168; 9.062/51.174; 25.159/280.869; residual 6/125; 119 ambíguas e 8.746 sem âncora. Reproduziu também os resultados M8 e a comparação histórica p=0,169212, sem executar a associação M9. Não executar `make charts` apenas para esta entrega: esse alvo também inclui extração e clonagem. Nenhum artefato original da validação foi substituído.

Verificação em 2026-11-15: figura e CSV gerados; 39 testes unitários passaram; `check_charts.py` passou 189 verificações, com 15 PNGs/scripts/entradas de alt text; `test_app.py` passou (10 abas, 14 figuras com tabelas e a figura adicional na galeria, 15 textos alternativos). Houve apenas o aviso esperado de contexto Streamlit em execução headless. `git diff --check` passou. A inspeção visual confirmou rótulos/contagens legíveis e a nota com ambiguidades, residual e exclusões. Os dois documentos foram relidos; sem associação M9, alteração de rótulos ou commit/push.

## Auditoria transversal: regeneração somente das imagens

Verificação final em 15/11/2026: nove imagens regeneradas diretamente (M0, M1, taxonomia, acessibilidade, M7, composição global, composição por faixa e as duas pontes), sem extração ou clonagem. 39 testes unitários, 189 checagens de gráficos e dashboard headless passaram; AST dos scripts e os 15 textos alternativos incorporados conferidos. Resumo M9 executado com 15 figuras presentes. Imagens afetadas inspecionadas visualmente; `git diff --check` passou. Nenhuma diferença em extrator v1, classificação M8, frame/amostra ou CSVs de rótulos originais. Registros históricos preservados e marcados, não usados como conclusões vigentes. Sem commit/push ou associação M9.

As correções editoriais não exigem extração ou clonagem. Executar os scripts chart diretamente com os CSVs/Parquet fixados; não usar make charts para essa finalidade. Foram revisados todos os scripts de geração e documentos em docs; os gráficos de taxonomia, indicador lexical, calibração de caminhos, categorias históricas e pontes exploratórias tiveram interpretações corrigidas. Rótulos never também mudaram no estilo compartilhado. O histórico de julgamentos permanece intacto, e registros antigos explicitamente marcados não são conclusões vigentes.
