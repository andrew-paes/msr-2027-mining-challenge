# Plano de trabalhos relacionados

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

**Registro:** 2026-11-15. **Status:** planejamento e curadoria; não é revisão sistemática nem comprovação de novidade. Entrega do manuscrito à orientadora: **2026-11-24**.

## 1. Origem e rastreabilidade

Este documento adapta o material de seleção e redação fornecido pela Letícia, incorporando as decisões discutidas com Andrew. A organização e a revisão editorial desta versão tiveram assistência de IA. Isso não constitui leitura independente ou validação humana dos artigos.

- Fonte original, preservada sem alterações: `C:\Users\andre\Downloads\MSR 2027\Relacionados.md`.
- SHA-256 da fonte na importação: `02ff60ded9b8051068fcb192b354777342fe6e4881637a95d980be0b5f5e9659`.
- CSVs e PDFs locais: `C:\Users\andre\Downloads\MSR 2027\Artigos`.
- Resultados e limites vigentes: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\short_paper_results.md`.
- M9 condicional/futuro: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m9_analysis_plan.md`.

Os caminhos locais documentam a origem no ambiente de trabalho; não substituem identificadores bibliográficos portáveis no artefato de submissão. PDFs de terceiros não serão adicionados ao Git por padrão. Não há commit/push autorizado nesta atividade.

**Estados de evidência:** (1) candidato; (2) metadados conferidos; (3) resumo examinado; (4) texto completo examinado; (5) afirmação vinculada a página/seção e revisada. A presença de um PDF não promove automaticamente seu estado de leitura. As marcações “verificado” do documento original são relatos de verificações anteriores, não confirmação automática de todas as afirmações nesta versão.

## 2. Escopo e posicionamento

- **RQ1:** usar a redação congelada acima; interpretação censitária por referência.
- **RQ2:** usar a redação congelada acima; categorias e composição observadas M8, descritivas/preliminares.
- **Acessibilidade:** exploratória; implementação e validação task-level fora do caminho crítico.

A contribuição proposta é a caracterização empírica da ausência de caminhos de código associados a tarefas OpenSpec concluídas (RQ1), complementada pela composição das categorias atribuídas pelo procedimento histórico no recorte M8 (RQ2). O artefato de reprodução sustenta essas análises; o piloto é desenvolvimento do instrumento, não validação do classificador. Não haverá nova auditoria humana nesta entrega; eventual avaliação em casos novos é trabalho futuro sem tamanho prometido. Trabalhos relacionados podem ser adjacentes: não precisamos encontrar um estudo idêntico para justificar a comparação. A novidade ainda depende das leituras pendentes.

O material da Letícia relaciona o estudo às direções da chamada sobre existência de arquivos referidos e localização temporal da implementação. Essa relação justifica relevância, mas não equivalência: nossas categorias de caminhos não medem integralmente implementação semântica, localização em PRs ou maturidade. Reconfirmar a chamada e registrar sua data de consulta antes da submissão.

### Limites obrigatórios de linguagem

- Referência, tarefa e arquivo distinto não são unidades intercambiáveis.
- Associação extraída a tarefa concluída não comprova uma declaração semântica explícita do autor nem uma ponte task-level M9 validada.
- Ausência de caminho não prova funcionalidade ausente; `never` significa nenhuma adição detectada no histórico recuperado e no escopo pesquisado.
- Aproximadamente 91% descreve formatos de referência com extensão, não arquivos reais confirmados.
- Estrelas serão chamadas de popularidade, não medida validada de maturidade.
- Não comparar diretamente proporções de URLs mortas com ausência de arquivos na âncora.
- Não alegar primazia ou predominância de uma linha de pesquisa sem busca e evidência suficientes. “To our knowledge” não substitui essa evidência.

## 3. Núcleo de leitura prioritária

Os **oito PDFs abaixo foram localizados em 2026-11-15**, diretamente em `C:\Users\andre\Downloads\MSR 2027\Artigos`. Nesta importação, seus textos completos não foram examinados. Ano, autores, versão e identificadores devem ser conferidos no próprio trabalho e em fonte primária antes de gerar a bibliografia final.

| Trabalho / identificador de busca | Função proposta | Pendência de evidência |
|---|---|---|
| Hill, *Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects: An Empirical Test of Spec-Driven Development Claims*; DOI `10.4230/LIPIcs.ESEM.2026.84` | Estudo próximo sobre artefatos de especificação e defeitos em PRs | Confirmar amostra de 88.052 PRs/119 repositórios, definição de artefato e escopo da ausência observada de saídas de ferramentas SDD; não extrapolar para eficácia de SDD |
| *The EPIC Framework for Spec-Driven Development*; arXiv `2610.07534` | Qualidade de artefatos SDD | Conferir autores, versão, 114 repositórios e uso da ISO/IEC/IEEE 29148; não tratar como medição do nosso gap |
| Hata et al., *9.6 Million Links in Source Code Comments: Purpose, Evolution, and Decay* | Analogia de evolução/decaimento de links | Conferir método, denominador e alcance da proporção de links mortos; não comparar numericamente com 10,3% |
| Borges e Valente, *What's in a GitHub Star? Understanding Repository Starring Practices in a Social Coding Platform* | Interpretar estrelas e seleção de repositórios | Identificar quais conclusões sustentam popularidade; não atribuir ao artigo uma validação negativa universal de maturidade |
| Rempel e Mäder, *Preventing Defects: The Impact of Requirements Traceability Completeness on Software Quality*; DOI `10.1109/TSE.2016.2622264` | Completude de rastreabilidade e qualidade | Conferir unidade, dados e desenho; não equiparar completude a presença de arquivo |
| Ghabi e Egyed, *Observations on the Connectedness between Requirements-to-Code Traces and Calling Relationships for Trace Validation*; DOI `10.1109/ASE.2011.6100087` | Validação de links existentes | Distinguir validade semântica de existência do alvo |
| Bird et al., *The Promises and Perils of Mining Git*; DOI `10.1109/MSR.2009.5069475` | Limitações da interpretação de históricos Git | Vincular cada ameaça citada à evidência efetivamente descrita no artigo |
| Kalliamvakou et al., *The Promises and Perils of Mining GitHub*; DOI `10.1145/2597073.2597074` | Seleção e interpretação de dados do GitHub | Distinguir limitações da plataforma das limitações de histórico Git |

### Referência obrigatória separada: SpecMine

O documento original indica Agarwal, Singhal, Breaux e Vasilescu, arXiv `2608.25202`, e Zenodo DOI `10.5281/zenodo.22102779`. **Conferir esses metadados, a versão/snapshot efetivamente utilizado e a forma de citação exigida antes de incorporar ao manuscrito.** Não deduzir versão do dataset pela data de um PDF ou pelo planejamento externo.

## 4. Literatura de apoio e reserva

- **Avaliação de rastreabilidade:** Kuang et al., *Can method data dependencies support the assessment of traceability between requirements and source code?*, DOI `10.1002/smr.1736`; Delater e Paech; Egyed et al. Abrir antes de atribuir métodos ou resultados específicos.
- **Recuperação issue–commit:** selecionar poucos representantes dentre ReLink, RCLinker/FRLink e EALink/BTLink. Explicar a diferença entre recuperar ligação ausente e verificar alvo de uma referência existente; não afirmar que toda a área resolve apenas um desses problemas.
- **Evolução de links:** Xiao et al., *18 Million Links in Commit Messages*, arXiv `2305.16591`; conferir autores, versão e veículo antes de citar.
- **Reprodução e método MSR:** Gonzalez-Barahona e Robles e candidatos dos CSVs sobre reprodução; Ayala et al. sobre caracterização metodológica. Não promover resumos a leitura integral.
- **SDD adicional:** examinar candidatos pertinentes do Axis 4 por título/DOI, sem depender dos números de linha anotados no documento original. Priorizar evidência diretamente útil, não quantidade de citações.

Não há meta de 16–22 referências. Trabalhos de domínio distante serão excluídos com justificativa, não apenas pelo nome da revista. Kuang permanece reserva para não ampliar o núcleo de oito leituras neste momento.

## 5. Protocolo de organização e depuração

### Entradas preservadas

1. `C:\Users\andre\Downloads\MSR 2027\Artigos\Spec-Driven Development\Axis 4 — Spec-Driven Development.csv`.
2. `C:\Users\andre\Downloads\MSR 2027\Artigos\Mining\Axis 3 — Mining Software Repositories.csv`.
3. CSVs em `C:\Users\andre\Downloads\MSR 2027\Artigos\Traceability`.
4. PDFs em `C:\Users\andre\Downloads\MSR 2027\Artigos` e subpastas.

A inspeção anterior encontrou 82 registros, 79 valores distintos não vazios no campo DOI e um registro sem DOI. A coluna `Source` contém títulos. Recontar na execução, pois os arquivos podem mudar. As marcações `Abstract`/`Full Text` não comprovam leitura.

### Procedimento

1. Inventariar arquivos e registros, preservando arquivo/linha de origem e valores originais.
2. Atribuir ID estável ao trabalho; normalizar DOI para comparação sem apagar o original.
3. Agrupar duplicatas por DOI e sinalizar conflitos. Título normalizado apenas sugere duplicatas. Não fundir automaticamente preprint e versão publicada.
4. Associar PDFs por título/metadados, marcando correspondências incertas.
5. Conferir metadados em fonte primária e registrar fonte/data. Distinguir publicação online de ano do volume.
6. Triar como `incluir-prioritario`, `incluir-apoio`, `reserva` ou `excluir`, sempre com justificativa e eixo temático.
7. Ler o núcleo prioritário e registrar pergunta, dados, unidade, método, validação, resultado pertinente, limitações e diferença para este estudo.
8. Para cada afirmação destinada ao paper, registrar página/seção e versão consultada. Se só houver resumo, limitar a afirmação e marcar `abstract-only`.
9. Gerar BibTeX somente com metadados conferidos; manter pendências explícitas.
10. Validar contagens, IDs, origens, duplicatas, chaves BibTeX e referências usadas no texto.

Não apagar originais nem aceitar automaticamente as duplicatas indicadas por números de linha no roteiro externo: confirmar por conteúdo e DOI.

### Produtos planejados (ainda não produzidos nesta entrega)

Local de curadoria acordado: `C:\Users\andre\Downloads\MSR 2027\Artigos\Curadoria`.

| Produto | Conteúdo mínimo |
|---|---|
| `literature_inventory.csv` | ID, origens, título, autores, DOI original/normalizado, ano, venue, versão, PDF e estado de leitura |
| `literature_duplicates.csv` | Grupo, registros associados, critério e decisão |
| `literature_screening.csv` | ID, eixo, prioridade, decisão, justificativa, responsável e data |
| `literature_evidence.csv` | ID, afirmação, página/seção, resultado pertinente, limite, responsável e data |
| `references_verified.bib` | Metadados bibliográficos conferidos |
| `search_log.csv` | Base, consulta, data, alcance e decisão sobre candidatos |
| `literature_summary.md` | Contagens, seleção, lacunas de evidência e pendências |

Na integração ao manuscrito, incorporar os produtos textuais necessários à rastreabilidade no repositório, com origem e versão. A localização definitiva desses produtos versionáveis será fixada antes de gerá-los; este documento não os apresenta como existentes. Evitar que o pacote final dependa apenas de caminhos em Downloads.

## 6. Buscas complementares delimitadas

Registrar consultas e datas em ScienceDirect e, conforme necessário, ACM, IEEE, arXiv e busca por referências. Não restringir recuperação à editora de uma única base.

Consultas candidatas, a adaptar à sintaxe da base:

- `("task list" OR checklist) AND (completion OR "marked as done") AND GitHub`
- `specification AND implementation AND (drift OR conformance) AND repository`
- `"code comment" AND inconsistency AND empirical`
- `"pull request" AND description AND "code changes" AND agent`
- `traceability AND (decay OR stale OR evolution)`

O tópico código–comentário continua pendente de exploração. A busca é dirigida, não sistemática. Não concluir ausência de literatura apenas porque nenhuma consulta retornou trabalho idêntico.

## 7. Rascunho para integração — provisório, não pronto para citação

As chaves abaixo são marcadores; não há BibTeX final associado nesta entrega. Toda afirmação deve passar pela matriz de evidências antes de ser incorporada. O texto evita reproduzir como confirmadas as contagens e generalizações do roteiro externo.

> **Related work.** Research on specification-driven development examines specification artifacts and their relationship to development outcomes [hill, epic]. SpecMine provides the corpus used in our study [specmine]. We focus on the presence of extracted code references at anchor commits and on procedure-assigned history categories, rather than defect outcomes or semantic implementation completeness.
>
> Requirements-to-code traceability research investigates link validity and completeness [ghabi, rempel], while issue–commit research also addresses recovery of missing links [recovery-selected]. Our measurement concerns an explicit extracted reference and the recorded presence of its target, not whether the target implements the requirement correctly.
>
> Studies of links in code comments provide an adjacent perspective on link evolution and decay [hata]. Their URL-based measurements are not directly comparable to file absence at a repository snapshot. Repository mining also requires care when interpreting Git histories and GitHub observations [bird, kalliamvakou]. We describe star bands as popularity groups, not as validated measures of repository maturity [borges].

Hill não será usado para afirmar que SDD não funciona; Hata não fornecerá um benchmark numérico para 10,3%; Borges não justificará uma equivalência universal entre estrelas e qualidade. Remover ou reescrever qualquer sentença que a leitura não sustente.

## 8. Submissão e uso do espaço

O planejamento vigente prevê quatro páginas de conteúdo e uma de referências, template IEEE, revisão duplo-anônima, seção de ética antes da conclusão, citação do dataset e declaração da versão utilizada. **Reconfirmar regras, template e exigências de artefato na chamada oficial antes da submissão**, registrando fonte/data. O relato externo sobre obrigatoriedade de Zenodo não será tratado aqui como regra confirmada.

Trabalhos relacionados terão espaço curto, sem meta rígida de 0,3 página. A evidência de comparação tem prioridade sobre acumular referências. As duas figuras já selecionadas permanecem; a curadoria não abre uma nova frente de resultados.

## 9. Responsabilidades e cronograma até 24/11

| Prazo | Atividade | Responsabilidade / critério |
|---|---|---|
| 15–16/11 | Integrar roteiro, inventariar PDFs e fixar núcleo | Preparação assistida; decisões científicas de Andrew; não confundir inventário com leitura |
| 17/11 | Triagem, leitura prioritária e buscas dirigidas | Andrew/Letícia conforme disponibilidade; assistência na organização; registrar evidências |
| 18–19/11 | Completar evidências e metadados; revisar contraste | Priorizar as oito leituras e afirmações vinculadas a páginas/seções; leituras extras condicionais |
| 20–21/11 | Integrar texto e bibliografia ao manuscrito | Apenas afirmações sustentadas; versão integral até 21/11 |
| 22–23/11 | Conferir citações, anonimização, espaço e rastreabilidade | Sem abrir busca ampla ou nova análise |
| 24/11 | Entregar versão completa à orientadora | Explicitar pendências, se houver |

Não há nova auditoria humana nesta entrega; a disponibilidade de Andrew e Letícia deve ser destinada à leitura e revisão do manuscrito, conforme combinarem. Preparação por IA não será apresentada como leitura humana independente. M9 e análise por tamanho de spec não são dependências desta etapa.

## 10. Histórico de decisões e pendências

### 2026-11-15 — importação revisada

- Material da Letícia incorporado com origem e hash; original preservado.
- Oito PDFs localizados; conteúdo integral não lido nesta atividade.
- Núcleo de oito inclui Borges; Kuang passa a reserva. SpecMine permanece obrigatório, separado.
- Removidas equivalência literal com as direções da chamada, meta de quantidade de referências e sugestão de análise por tamanho como automaticamente barata.
- Substituídas afirmações de novidade e vínculo semântico task-level por posicionamento delimitado.
- Rascunho reescrito como provisório; produtos de curadoria distinguidos dos já existentes.

### Próximas ações

- Executar inventário/deduplicação e escolher destino versionável dos produtos necessários ao paper.
- Ler os oito trabalhos e preencher evidências, sem promover disponibilidade de PDF a leitura concluída.
- Conferir metadados e versão do SpecMine efetivamente utilizada.
- Verificar tópicos adjacentes pendentes, inclusive inconsistência código–comentário.
- Revisar o rascunho com Andrew e Letícia e integrá-lo ao manuscrito.
