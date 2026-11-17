# Done but Missing: Measuring the Reference-to-Code Gap in OpenSpec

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

**Draft — 2026-11-15.** RQ1 is a reference-level census; RQ2 is secondary, descriptive and preliminary. Neither establishes implementation failure or causality. The task-level accessibility association has not been executed.

## Contribuição e escopo aprovados — 15/11/2026

A contribuição central é uma caracterização empírica da ausência de caminhos de código associados a tarefas OpenSpec concluídas (RQ1), complementada pela descrição da composição das categorias atribuídas pelo procedimento de análise histórica no recorte M8 e por faixas de popularidade (RQ2). O artefato de reprodução sustenta as análises; reprodutibilidade não equivale a validade de todas as decisões. A novidade frente à literatura ainda depende das leituras pendentes.

**Sem nova auditoria humana nesta entrega.** As categorias M8 são saídas do procedimento, não fatos históricos confirmados por humanos, causas reais das ausências ou evidência de funcionalidade não implementada. Não estimar precisão do classificador a partir do piloto nem generalizar proporções não ponderadas para todas as referências ausentes.

O piloto intencional de sete casos examinou a apresentação das evidências e esclareceu renomeações de entrada seguidas de exclusão e exclusões na própria âncora. Foi desenvolvimento do instrumento, não avaliação de desempenho. P06/P07 foram adjudicados; P03 permaneceu desconhecido. A revisão humana 1.2 não modifica o procedimento que produziu os resultados abaixo. Registro: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`.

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

**Legenda proposta:** proporção de referências registradas como ausentes entre referências associadas a tarefas concluídas com âncora não nula, no total e por papel do caminho do artefato. Cada grupo tem seu próprio denominador. O total inclui 119 ambiguidades e o residual de 6 ausentes/125 referências; 8.746 referências sem âncora são excluídas. Não são contagens de tarefas ou arquivos distintos nem comprovação de funcionalidade ausente.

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

**Legenda proposta:** composição não ponderada das categorias atribuídas pelo procedimento histórico às referências ausentes com caminhos relativos e extensão, por popularidade. `never` significa nenhuma adição detectada no histórico recuperado, não funcionalidade nunca implementada. Os nomes das categorias são os da execução automática histórica, não confirmação de que o script implementa o codebook humano 1.2. Há resultados de 44/50, 41/45 e 52/57 repositórios selecionados por faixa; cobertura incompleta não tem causa específica demonstrada pelo CSV. Sem validação de desempenho por nova auditoria humana.

**Tabela de suporte:** cobertura M8 em `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_sample_coverage.md`, gerada por `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m8_sample_coverage.py`. Inclusão no corpo depende do espaço; não requer terceira figura. Os PNGs foram simplificados para apresentação, mas a legibilidade final ainda deve ser conferida no tamanho efetivo do manuscrito; não há garantia de leitura em uma coluna apenas por passarem no verificador técnico.

**Short-paper figure selection.** Use only Figures 1 and 2. Report global M8 proportions in the table above. Accessibility/M9 is outside this short; its historical results remain in the dedicated project records. `chart_outcomes.png`, `chart_bridge.png`, `chart_bridge_repo.png` and the older `chart_census.png` remain project artifacts but are not figures in this short.

**Interpretation and limitations.** `never` means no addition was detected for the resolved path in the recovered Git history searched by the procedure (`--all`), not that functionality was never implemented. The history search spans retrieved refs, not all historical or inaccessible branches. A deletion category reflects detected prior history, not non-implementation. The procedure does not propagate Git command failures distinctly from empty output; temporal rules use commit dates without establishing anchor ancestry, and rename/basename handling requires further validation. Categories are not independently adjudicated ground truth. The observed proportions are unweighted and describe classified references, not population estimates for all missing references or bare filenames.

## Limitations and future work

The main measurement limitation for RQ2 is that procedure-assigned historical categories have not undergone a new human performance evaluation. The development pilot does not resolve this limitation. A future evaluation requires a separate sampling and analysis plan, excluding development cases; no audit size is promised here. Accessibility/M9 is outside the present contribution; its separate plans and historical results remain project records, not findings of this short.

- Extending traceability beyond OpenSpec requires a comparable, validated completion/anchor measurement; the multi-tool lexical observation does not provide that measurement.
- Population estimation for M8 requires reconstructing inclusion probabilities by star band **and language**, addressing nonresponse, and defining the eligible reference population. Aggregate band fractions alone are insufficient.
- Audit the 15 unavailable sample repositories and assess nonresponse sensitivity; audit and validate the history classifier, then extend coverage to ambiguous bare filenames with explicit resolution rules. Do not infer deletion/privacy or missingness mechanisms solely from clone failure.

No claim of first-ever measurement, causal AI attribution, or proven implementation failure is made.
