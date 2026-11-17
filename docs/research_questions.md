# Perguntas de pesquisa congeladas — contrato de escopo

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

**Versão 1.0, fixada em 2026-11-15.** Este é o contrato de escopo do short *Done but Missing: Measuring the Reference-to-Code Gap in OpenSpec*. A fonte textual única é `docs/research_questions.json`; `check_research_questions.py` confere as cópias nos documentos. As versões PT/EN são redações canônicas correspondentes, não perguntas diferentes.

## Interpretação fixa

- RQ1: unidade referência associada a tarefa concluída, âncora não nula; presença/ausência conforme o dataset. Manter ambiguidades e exclusões explícitas. Mudanças ativas/arquivadas são papéis operacionais do caminho do artefato, não estados inferidos de maturidade.
- RQ2: universo observado M8 com `relative_ext`; composição atribuída pelo procedimento e comparação descritiva entre faixas 0–9, 10–99 e 100+ estrelas. Não são estimativas populacionais automaticamente ponderadas. Não é investigação direta de implementação semântica, intenção ou localização em PRs.
- **Escopo de entrega confirmado em 15/11/2026:** sem nova auditoria humana. Piloto encerrado como desenvolvimento do instrumento; RQ2 descreve categorias atribuídas pelo procedimento, não desempenho validado. Eventual auditoria, distribuição por repositório e sensibilidades futuras não criam RQs novas. Inferência não é exigência desta formulação.
- Acessibilidade é histórica/exploratória e M9 é trabalho condicional futuro, não RQ3 do short. Tamanho de spec é extensão opcional, não requisito.
- Resultados, força da evidência e discussão podem mudar com a auditoria sem mudar a pergunta. Não preservar conclusões erradas para manter o plano.

## Regra de mudança excepcional

Não alterar por preferência estilística, conveniência de análise, resultado não significativo ou inclusão de outra técnica. Só propor alteração se um problema demonstrado de construto, dados, elegibilidade ou viabilidade comprometer materialmente a validade ou contribuição do paper.

Antes de qualquer mudança: registrar problema e evidência, impacto sobre resultados, alternativas que preservam as RQs e justificativa da insuficiência dessas alternativas; obter aprovação explícita de Andrew e revisão com a orientadora quando disponível. Versionar a nova decisão, preservar a redação anterior no histórico e atualizar fonte única, cópias, testes e manuscrito juntos. Não editar somente um documento ou reinterpretar retrospectivamente a decisão.

Trechos históricos preservados devem estar rotulados como históricos/substituídos. Perguntas locais de milestones não substituem as RQs. Documentos externos em Downloads são fontes históricas, não o contrato vigente; qualquer exportação futura deve usar a redação canônica.

## Verificação

Na raiz do projeto, executar `python -B check_research_questions.py`. A checagem detecta divergências entre cópias; não impede uma edição deliberada simultânea da fonte e dos documentos. A regra de aprovação acima permanece necessária.

## Histórico

- 2026-11-15, v1.0: consolidada RQ1 ativa/arquivada e RQ2 categorias históricas mais composição por popularidade. Corrigida omissão desta segunda parte no rascunho de resultados. Hipótese histórica de acessibilidade não foi promovida a RQ do short. Sem alteração dos dados ou rótulos M8.
