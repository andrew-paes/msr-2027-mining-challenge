# Piloto M8 — revisão técnica e adjudicação

**Registro de 15/11/2026. Estado vigente: revisão técnica concluída; P06/P07 adjudicados; piloto encerrado como desenvolvimento do instrumento.** Sem nova auditoria humana nesta entrega. Manifestações, retificações e origem das confirmações: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`; parecer técnico v2: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_parecer_tecnico_v2.md`.
Este documento separa observação técnica, relato dos participantes, proposta metodológica e decisão humana. Não é terceiro julgamento humano nem validação do classificador. Não contém as etiquetas automáticas dos casos.

## Fontes e preservação

Raiz absoluta: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`.

- Formulários originais: `data/m8_audit_pilot_v2/Andrew/respostas_Andrew.csv` e `data/m8_audit_pilot_v2/Leticia/respostas_Leticia.csv`.
- Dossiês iniciais: `data/m8_audit_pilot/Andrew/P01.md` a `P07.md`; v2: `data/m8_audit_pilot_v2/{Andrew,Leticia}/P01.md` a `P07.md`.
- Registro técnico com SHA-256 dos insumos, correspondência por comando/ocorrência e comparação dos resultados: `data/m8_audit_pilot_review_20261115.json`.
- Verificador somente de leitura: `check_m8_pilot_review.py`; regressões: `test_m8_pilot_review.py`.

Os caminhos relativos deste documento são resolvidos a partir da raiz absoluta acima. Não foram alterados formulários, dossiês, saídas brutas, classificações ou amostras históricas. Os hashes permitem verificar preservação a partir desta revisão, não provam ausência de alterações anteriores.

## Observado: estrutura e respostas

Ambos os CSVs têm as colunas esperadas, sete IDs únicos P01–P07, valores de julgamento permitidos e campos obrigatórios preenchidos. Os tempos correspondem aos intervalos registrados. O campo `blockers` vazio de Letícia não é convertido em declaração de ausência de bloqueio ou de assistência. Nenhum formulário dispõe de declaração específica de assistência; sua ausência não comprova independência.

| Aspecto | Respostas iguais |
|---|---:|
| Interpretação do caminho | 7/7 |
| Estado na âncora | 7/7 |
| Suficiência da evidência | 6/7 |
| Categoria histórica | 6/7 |

Contagens descritivas de treinamento intencional, sem precisão, kappa ou intervalos de desempenho.

| Caso | Andrew | Letícia | Encaminhamento |
|---|---|---|---|
| P01 | `created_later` | `created_later` | Sem divergência de categoria |
| P02 | `never` | `never` | Conclusão limitada às refs pesquisadas |
| P03 | `nao_determinavel` | `nao_determinavel` | Âncora indisponível; manter desconhecido |
| P04 | `never` | `never` | Conclusão limitada às refs pesquisadas |
| P05 | `deleted_before_anchor` | `deleted_before_anchor` | Sem divergência de categoria |
| P06 | `deleted_before_anchor` | `nao_determinavel` | Prioridade entre renomeação de entrada e exclusão |
| P07 | `nao_determinavel` | `nao_determinavel` | Exclusão na própria âncora |

P06 também diverge em suficiência: Andrew marcou `sim`, Letícia `parcial`. Não foi detectada divergência entre ambos sobre a ausência na árvore, mas isso não transforma a concordância em prova de correção.

## Observado: reconciliação das evidências

Comparação dos sete dossiês iniciais (decodificando seus blocos JSON) com os sete arquivos brutos v2: **todos os comandos compartilhados têm retorno, timeout, stdout e stderr idênticos**. O único comando inicial sem equivalente v2 é o clone, em E001. Não há comandos exclusivos da v2. Comandos repetidos são pareados pela ordem de ocorrência, sem reutilização.

| Caso | IDs iniciais | IDs v2 correspondentes | ID inicial sem correspondente |
|---|---|---|---|
| P01 | E002–E018 | E001–E017 | E001: clone |
| P02 | E002–E016 | E001–E015 | E001: clone |
| P03 | E002–E009 | E001–E008 | E001: clone |
| P04 | E002–E016 | E001–E015 | E001: clone |
| P05 | E002–E020 | E001–E019 | E001: clone |
| P06 | E002–E020 | E001–E019 | E001: clone |
| P07 | E002–E020 | E001–E019 | E001: clone |

Os dossiês v2 de Andrew e Letícia são idênticos entre si em cada caso. A renderização inicial difere da v2; a igualdade acima refere-se aos registros de comandos e resultados, não aos bytes dos dois formatos de apresentação.

Andrew cita um ID inexistente na v2 em cada caso: P01 E018; P02 E016; P03 E009; P04 E016; P05–P07 E020. Todos os IDs por ele citados existem no snapshot inicial. Todos os IDs de Letícia existem na v2. **A compatibilidade dos IDs, isoladamente, não comprova qual pacote foi consultado.** A confirmação posterior de primeira versão/numeração para ambos está registrada abaixo; não foi inferida pelo agente a partir dos IDs. Não atribuir erro ao participante nem reescrever suas citações.

A correspondência recupera a rastreabilidade da numeração inicial, posteriormente confirmada para ambos pelo responsável pelo estudo. A igualdade dos registros compartilhados não indica necessidade de refazer sete avaliações por mudança factual de coleta. Identificadores devem ser citados com versão do pacote; E### isolado não é estável globalmente. A observação técnica no parágrafo anterior descreve o diagnóstico anterior às confirmações, não uma pendência vigente.

## Retificações e confirmações posteriores — estado vigente

- Letícia preencheu em **15/11/2026**, não em 16/11/2026, conforme correção confirmada transmitida pelo responsável pelo estudo. O formulário original permanece intacto, sem novos instantes UTC ou duração recalculada.
- Primeira versão, primeira numeração: **confirmado para Andrew e Letícia**. As citações originais não são alteradas.
- Ambos declaram não ter tido conhecimento prévio específico dos casos, acesso às etiquetas automáticas, consulta recíproca ou assistência de IA no preenchimento original. IA apenas na revisão posterior para gramática, formatação e coerência textual, com identificador informado “ChatGPT 6.1 Sol”. Origem e transcrições no registro de adjudicação; não se trata de verificação independente pelo agente.

## Decisão de processo aprovada na conversa

Decisão vigente: RQ1 central; RQ2 descritiva das categorias atribuídas pelo procedimento, com limitações explícitas. **Não haverá nova auditoria humana nesta entrega**, nem compromisso de 80 casos. Isso substitui a intenção anterior de definir orçamento para auditoria principal. Preservar RQs, respostas e resultados históricos; escrever o paper e integrar literatura. Avaliação futura exige plano próprio, sem tamanho prometido.

## Esclarecimentos submetidos — posteriormente aprovados pelos dois

### P06: renomeação de entrada seguida de exclusão

As saídas mostram R100 de `src/shared/resolve-jiti.ts` para `packages/shared/src/resolve-jiti.ts` em `8ce152c`, depois exclusão em `0446bf8`; ambos os eventos são ancestrais da âncora. Na v2: E014 contém a trajetória; E016 e E018 verificam a ancestralidade desses eventos. Isso sustenta discutir uma regra, não substituir os julgamentos humanos.

**Proposta:** classificar pelo evento sustentado que explica a ausência do caminho na árvore da âncora. Renomeação de entrada não impõe `renamed`; registrar a trajetória na justificativa. Se a exclusão posterior explica a ausência sem conflito de recriação/branches, considerar `deleted_before_anchor`. Trajetória conflitante não resolvida permanece não determinável.

**Pergunta idêntica aos dois:** essa regra resolve P06? Informar categoria, suficiência, evidências e razão, ou explicar a dúvida remanescente.

### P07: exclusão na própria âncora

E014 v2 registra a exclusão no próprio commit-âncora `e4a0fa8`; E016/E017 comparam esse commit consigo mesmo. Retorno 0 nesse caso inclui igualdade: não prova ancestralidade estrita.

**Proposta:** incluir remoção em ancestral **ou no próprio commit-âncora** no alcance operacional de `deleted_before_anchor`, distinguindo os dois na justificativa. Preservar a etiqueta histórica por compatibilidade e documentar a ampliação de sua definição candidata; não alterar o CSV histórico.

**Pergunta idêntica aos dois:** aceitam essa definição operacional? Qual categoria e suficiência atribuem a P07 após o esclarecimento, com evidências, ou que dúvida permanece?

## Registro humano concluído

| Caso | Resposta posterior de Andrew | Resposta posterior de Letícia | Decisão conjunta / dúvida residual |
|---|---|---|---|
| P06 | `deleted_before_anchor`; suficiência `sim` no histórico recuperado | `deleted_before_anchor`; suficiência `sim` nas referências disponibilizadas | Regra aprovada, com ressalva para recriações e trajetórias conflitantes; v2 E014/E016/E018 |
| P07 | `deleted_before_anchor`; suficiência `sim` | `deleted_before_anchor`; suficiência `sim` | Regra inclusiva aprovada: removido até a âncora, inclusive; v2 E014/E016/E017 |

Manifestações atribuídas a Andrew Paes e Leticia Batista, ambas com data declarada de 15/11/2026, transcritas do material fornecido pelo responsável pelo estudo. O agente registra decisões recebidas, não produz julgamentos em nome dos participantes. Justificativas e retificações completas no registro de adjudicação. Regras incorporadas na revisão operacional 1.2; originais preservados.

As declarações de proveniência foram recebidas e estão sintetizadas acima. Não é necessário solicitar novamente os mesmos esclarecimentos. A organização e as propostas técnicas deste documento são assistidas por IA, separadamente da avaliação original declarada pelos participantes.

## Escopo, esforço e condição de parada

P02 e P07 mencionam exclusão no contexto textual. Ausência pode ser compatível com a ação solicitada; não prova tarefa não implementada nem prova correção funcional. Não acrescentar agora campo obrigatório de ação: registrar contexto nas justificativas e na discussão qualitativa.

Andrew: 82 minutos, mediana 12; Letícia: 143 minutos, mediana 21, conforme registros originais. Não há projeção de esforço nem amostra humana principal a executar nesta entrega. A proposta anterior de 80 casos não foi adotada.

**Critérios de encerramento atendidos:** referências rastreáveis e limites explícitos; manifestações P06/P07 recebidas; P03 desconhecido por âncora indisponível; revisão operacional 1.2 congelada sem ambiguidade essencial pendente identificada; originais preservados. Piloto encerrado como desenvolvimento do instrumento, não avaliação do desempenho automático.

Não repetir os sete casos nem iniciar nova rodada. Eventual avaliação futura requer plano específico e exclusão dos casos de desenvolvimento. Não calcular métricas de validação com o piloto, abrir M9 ou alterar RQs para este fechamento. As regras humanas revisadas não foram aplicadas retroativamente ao classificador nem às suas saídas.

## Reprodução e verificações

Na raiz absoluta acima, executar `python -B -m unittest test_m8_pilot_review test_m8_audit_pilot test_research_questions -v`, `python -B check_research_questions.py` e `git diff --check`.

`python -B check_m8_pilot_review.py` imprime o diagnóstico determinístico sem escrever. Para uma nova saída, usar `--output` com caminho absoluto novo; o programa recusa sobrescrita. Comparar a saída regenerada com `data/m8_audit_pilot_review_20261115.json` e conferir os hashes dos insumos. Não requer rede, clone, nova classificação ou leitura de manifestos com etiquetas. A comparação de hashes verifica preservação; os testes não validam a correção dos julgamentos humanos.

**Verificação técnica anterior, 15/11/2026:** nove testes passaram (reconciliação, gerador do piloto e RQs); verificador das RQs confirmou oito documentos; `git diff --check` passou. A regeneração em memória coincidiu integralmente com o JSON preservado e os 30 hashes de insumos conferiram. O diagnóstico JSON preserva a etapa técnica anterior às manifestações; não é registro de adjudicação. A atualização documental posterior não modifica seus insumos.

**Verificação após o fechamento documental, 15/11/2026:** 11 testes passaram, incluindo `test_chart_paper_gap`; RQs idênticas nos oito documentos; `git diff --check` sem erros. Diagnóstico regenerado em memória idêntico e 30 hashes preservados. Conferidos textos UTF-8, delimitadores Markdown, revisão operacional 1.2 e escopo sem nova auditoria. Não houve alteração dos formulários, dossiês, JSON técnico, saídas do classificador ou RQs; sem commit/push.