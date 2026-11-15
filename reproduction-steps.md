# Passos de reprodução: registro da pesquisa

> Companion: `reasoning.md` explains the line of reasoning: the *why* behind each milestone (M0–M8), with the charts and the decisions. Each **M#** section below is the *how* (the recipe) of the same-numbered milestone in `reasoning.md`.

This document is written like a recipe: first the ingredients (the data sources, tools, and access I needed, and why each one was necessary), then the method (the concrete steps I performed, in order). Each step is told in prose and is followed by a bullet list of the data source, the commands, and the output, so that another person can reproduce the analysis and regenerate every result. The installation and configuration commands live in the README; the scripts live in this repository.

The MSR 2027 challenge offers two datasets: **GitSkills** (agent skills) and **SpecMine** (spec-driven development). I explored both, then scoped the study to SpecMine: its traceability question (does a spec task marked *done* actually ship as code?) was both the most novel and the most data-supported. GitSkills is out of scope here and appears only as the scoped-out alternative; every ingredient and step below concerns SpecMine.

## Reproduce the milestones (command checklist)

Each milestone is a standalone script that prints its number and, where relevant, the chart it uses. Run them in order; the expected result is the comment on each line:

```powershell
py m0_sample_stats.py   # skew 11.4
py m1_sample_full.py    # 6.1% specs / 89% PRs
py m2_pivot.py          # 5,992 merged / 0 rejected
py m3_census.py         # 34,227 = 10.3%; 17.7% change_proposal vs 9.0% archived
py m4_discovery.py      # 0 / 1 / 2 / NULL
py m5_taxonomy.py       # 91% real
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

## Key findings

The full SpecMine v1.0 dataset reframes the earlier sample numbers. 435,401 OpenSpec task-to-code references span 7,076 repositories and 61,295 tasks.md files; 34,227 references (10.3% of the 332,168 with a resolvable anchor) are marked done but have no code at the anchor commit, and 91% of those are genuine file references (17,799 clean relative paths and 13,326 bare filenames) rather than non-file noise (3,102). The accessibility census over all 470,795 specs found 97,883 requirement lines across 10,717 repositories, of which 27.1% (26,529) carry a verifiable criterion; formal spec tools (openspec 37.0%, speckit 35.6%) state verifiable accessibility requirements far more often than informal specs (docs_embedded 8.9%, root_bare 12.9%). The gap concentrates in active changes: the missing rate is 17.7% among change_proposal references versus 9.0% among archived ones (and tasks.md exists only under openspec/changes/, so living specs contribute none).

Of "done but missing" references, 54.5% are genuinely never implemented (code never committed on any branch; median per-repository rate 66.7%), 29.5% were written then deleted before the anchor, and only 9.2% are late implementations. The never/deleted composition inverts with repository maturity: churn dominates in 0-star repositories, while non-implementation dominates in serious repositories. Repositories whose specs carry accessibility requirements leave more of their missing references genuinely never implemented (60.4% vs 41.5%), and the gap persists within every star bucket.

## Open questions

It is still unclear whether accessibility requirements are concentrated in UI frameworks or spread across domains.

- **Resolved:** whether the messy code paths hide a different ratio: **no.** `never` dominates even after removing non-file references: 84% are genuinely absent at the anchor (54.5% never + 29.5% deleted), and only 9.2% are late implementations.
- **New:** why the composition inverts with maturity: why do 0-star repositories show write-then-delete (churn) while serious repositories show genuine non-implementation?
- **New:** whether the spec_role effect survives within maturity buckets: is the change_proposal gap (17.7% vs 9.0% archived) a lifecycle effect, or does it confound with the star-bucket inversion from R3?
