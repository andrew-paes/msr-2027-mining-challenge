# Auditoria M8 — protocolo do piloto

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

**Versão:** revisão operacional 1.2, congelada em 2026-11-15 após as manifestações sobre P06/P07. **Não é validação independente do classificador.** Esta revisão documenta o instrumento desenvolvido; não modifica o script nem as classificações históricas.

**Estado atual:** piloto encerrado como desenvolvimento do instrumento; P06/P07 adjudicados e P03 não determinável. Manifestações e retificações em `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_adjudicacao.md`. Não haverá nova auditoria humana nesta entrega: RQ2 descreve saídas do procedimento com limitações explícitas. As instruções de coleta abaixo documentam a rodada original; as regras 1.2 são posteriores à coleta. Não sobrescrever respostas nem atribuir a versão revisada às avaliações originais.

## Objetivo e escopo

Treinar Andrew e Letícia, testar evidências e tornar o codebook compreensível. São sete referências reais de sete repositórios, escolhidas por diversidade das categorias históricas com ordenação SHA-256 determinística. A seleção é intencional, não probabilística. IDs P01–P07 não revelam categoria. A intenção inicial de preparar uma avaliação principal não é requisito do short; nova auditoria foi retirada do escopo.

Não calcular precisão, kappa ou intervalos de validação a partir deste treinamento. A revisão operacional está congelada; eventual avaliação futura requer novo plano e exclusão das identidades usadas no desenvolvimento. Não há população/amostragem humana principal a definir nesta entrega.

**Unidade:** uma linha M8 identificada por repositório, caminho referido, artefato e âncora. Não é julgamento de implementação da tarefa. Não avaliar acessibilidade/M9.

## Arquivos e separação

Raiz dos pacotes a distribuir: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot_v2`.

O diretório `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot` é um snapshot técnico inicial com apresentação menos legível; não distribuí-lo. A versão v2 exibe as saídas em texto e preserva dados brutos separadamente. Nenhuma resposta humana havia sido preenchida na preparação. Na coleta, seis casos têm evidências recuperadas e P03 tem âncora indisponível; este último treina o tratamento de desconhecidos, sem imputação.

- Andrew recebe somente a subpasta `Andrew` e este protocolo.
- Letícia recebe somente a subpasta `Leticia` e este protocolo.
- `COORDENACAO_NAO_COMPARTILHAR` contém identidade e etiqueta histórica: não abrir antes de entregar os julgamentos independentes.
- `collection_status.json` registra disponibilidade da coleta, sem categorias.

Separação por pastas é uma convenção, não controle de acesso. O responsável pela distribuição deve enviar cópias separadas. Andrew pode já conhecer dados históricos; registrar conhecimento prévio em `blockers`. A cegueira não pode ser garantida retrospectivamente.

Cada pasta tem sete dossiês Markdown, um `respostas.csv` individual em UTF-8 com BOM e instruções breves. Os formulários começam sem julgamentos. Não editar dossiês nem preencher o arquivo do outro avaliador. Usar planilha que preserve UTF-8 ou editor de texto; não alterar IDs nem nomes de colunas.

## Como avaliar cada caso

1. Anotar `started_utc` e iniciar cronômetro. Ler referência, artefato e âncora.
2. Conferir disponibilidade e códigos de retorno. Falha/timeout não é evidência de ausência.
3. Ler o artefato na âncora, se recuperado. A extração não identifica necessariamente a linha exata ou prova que a referência é semanticamente um arquivo. Se houver múltiplas ocorrências ou contexto insuficiente, registrar a ambiguidade.
4. Julgar a interpretação do caminho. O caminho operacional mostrado reproduz uma regra do resolvedor, não impõe sua interpretação. Registrar alternativa plausível e evidência se necessário.
5. Conferir a entrada exata na árvore da âncora. Uma correspondência por basename em outro diretório não é presença do caminho exato; pode motivar dúvida sobre resolução.
6. Examinar adições, remoções e renomeações. Datas isoladas não demonstram ancestralidade. `merge-base --is-ancestor A B`: retorno 0 confirma A ancestral de B; 1 nega; outro retorno é erro. Não inferir relação antes/depois quando commits estão em branches divergentes.
7. Preencher todos os campos de julgamento com IDs E001 etc. e justificativa. Uma lista vazia de adições só sustenta a categoria limitada ao histórico pesquisado se o comando foi bem-sucedido e o escopo é adequado.
8. Registrar tempo e `finished_utc`. Se não conseguir resolver, marcar não determinável e explicar. Não passar horas em um caso: após cerca de 15 minutos, registrar a dúvida e pedir complementação.

Não é necessário saber executar Git para ler o dossiê. Caso as saídas sejam insuficientes ou pouco compreensíveis, essa é uma descoberta do piloto: registrar e pedir material adicional. Não adivinhar a resposta.

## Campos e valores permitidos

| Campo | Valores / preenchimento |
|---|---|
| `case_id`, `reviewer` | Preenchidos; não alterar |
| `started_utc`, `finished_utc` | ISO 8601, ex.: `2026-11-16T13:00:00Z`; não inventar horário retroativamente |
| `minutes` | Tempo aproximado gasto no caso |
| `evidence_sufficient` | `sim`, `parcial`, `nao` |
| `path_interpretation` | `claro`, `ambiguo`, `nao_determinavel` |
| `anchor_state` | `presente`, `ausente`, `ambiguo`, `nao_verificavel` |
| `history_category` | Uma categoria abaixo ou `nao_determinavel` |
| `evidence_ids` | IDs E### relevantes, separados por ponto e vírgula |
| `justification` | Explicar caminho, árvore e trajetória; citar commits se necessário |
| `blockers` | Falhas, contexto insuficiente, limites de histórico, conhecimento prévio; `nenhum` se não houver |

## Codebook histórico operacional — revisão 1.2

As regras abaixo incorporam os esclarecimentos aprovados após a rodada original. São mais explícitas que o script histórico; não demonstram que ele as executa. Divergências podem decorrer da regra ou da execução; não são automaticamente erro de código. Nenhum resultado original é reescrito.

| Categoria | Evidência necessária |
|---|---|
| `renamed` | Renomeação detectada envolvendo o caminho e uma trajetória plausível que explica sua ausência na âncora; distinguir entrada e saída e registrar origem/destino e relação temporal/ancestral. Renomeação de entrada não determina por si só esta categoria: se exclusão posterior explica a ausência sem recriação ou conflito relevante não resolvido, usar `deleted_before_anchor`. Uma renomeação em qualquer branch não basta por si só. Similaridade Git não comprova equivalência funcional. |
| `created_later` | Ausente na âncora e adição em descendente da âncora, sem evidência recuperada de existência anterior relevante. Registrar limites se houver múltiplas branches ou adições. Data posterior isolada não basta. |
| `deleted_before_anchor` | Evidência de existência e remoção em ancestral da âncora **ou no próprio commit-âncora**, compatível com ausência nela: **removido até a âncora, inclusive**. Distinguir os dois limites na justificativa e registrar eventual recriação ou movimento. Igualdade não comprova anterioridade estrita; data anterior isolada não basta. Não há prioridade automática da exclusão sobre trajetórias conflitantes não resolvidas. |
| `never` | Nenhuma adição detectada para o caminho interpretado, com comandos bem-sucedidos e histórico recuperado documentado. Não significa nunca implementado nem ausência em branches apagadas. Se o escopo for insuficiente, usar não determinável. |
| `other` | Evidência suficiente para caracterizar um caso que não se enquadra nas categorias anteriores, com explicação. Não é recipiente para falha de coleta. |
| `nao_determinavel` | Evidência insuficiente, conflito não resolvido, âncora ausente, caminho sem interpretação segura ou múltiplas trajetórias sem decisão sustentada. |

Se mais de uma categoria parecer defensável, não forçar prioridade: registrar `nao_determinavel`, alternativas e evidências. Se a referência estiver presente, registrar `presente`; não forçar trajetória de ausência e explicar a inconsistência. Não usar `alternative_path` como categoria ativa: registrar a alternativa na justificativa e a dúvida de caminho.

## Limites dos dossiês

- Snapshot atual dos clones, não reprodução garantida do histórico de julho.
- Todas as refs recuperadas pelo clone são registradas; não são todos os históricos possíveis do projeto.
- Árvore completa com separadores NUL exibidos como quebras de linha: pode ser extensa; pesquisar o caminho e usar a comparação exata derivada, sem tratá-la como julgamento humano. A saída bruta é preservada separadamente na coordenação.
- Clones sem checkout podem mostrar muitas entradas `D` em `status --porcelain`. Isso não evidencia remoções históricas: o estado relevante é a árvore do commit-âncora, não o diretório de trabalho.
- Até 60 eventos de adição/remoção têm testes de ancestralidade; o dossiê informa cobertura. Exigir complementação se faltar evento relevante.
- Não há classificação histórica sugerida nem resultado da reexecução no pacote cego. O controle completo de deriva ficará separado para coordenação antes da comparação final com o classificador.
- O gerador não preenche julgamentos. A assistência efetivamente usada pelos participantes deve ser declarada; não é possível afirmar sua ausência apenas inspecionando os CSVs. Comandos e saídas não são padrão-ouro.

## Pedido de complementação e adjudicação

Enviar apenas case_id e dúvida factual ao coordenador, não a hipótese de categoria ao outro avaliador. Evidência adicional deve ser entregue de forma idêntica aos dois e identificada como E-extra, com data. Não atualizar silenciosamente o snapshot.

Depois de ambos entregarem cópias datadas, preservar respostas originais. Só então comparar respostas, discutir divergências e registrar: caso, campos divergentes, evidência, decisão (ou desconhecido) e mudança proposta no codebook. A etiqueta automática pode ser revelada após a primeira discussão humana, como comparação, não como gabarito. A concordância do piloto serve para depurar regras, não validar desempenho.

## Instruções individuais

**Pós-entrega — concluído:** manifestações P06/P07 e confirmações de proveniência registradas separadamente. Ambos confirmam primeira versão/numeração e ausência de conhecimento prévio específico, acesso às etiquetas, consulta recíproca e IA durante o preenchimento original. IA declarada apenas na revisão posterior para gramática, formatação e coerência textual. São declarações transmitidas pelo responsável pelo estudo, não verificação independente pelo agente. Não redistribuir os sete casos nem iniciar outra rodada: nova auditoria está fora desta entrega; 80 referências não é compromisso.

**Referências de evidência:** registrar versão do pacote junto com E###. O ID isolado é local ao snapshot e mudou entre as duas coletas. Para futuras distribuições, congelar pacote e hashes; reutilizar a mesma identificação somente para conteúdo idêntico, documentando qualquer adição/substituição. A correspondência inicial/v2 está no relatório; não renumerar dossiês já distribuídos.

### Andrew

1. Abra somente a pasta `Andrew` e este protocolo; não abra a coordenação nem `classification_results.csv` para procurar respostas.
2. Preencha seus sete casos sem consultar Letícia. Declare qualquer caso previamente conhecido.
3. Não envie sua planilha, categorias ou impressões a ela durante essa rodada.
4. Ao terminar, entregue uma cópia datada de `respostas.csv`; mantenha o original.
5. Combine a discussão apenas quando a entrega da Letícia também estiver preservada. Se você distribuir evidência extra, não acrescente sua interpretação.

### Letícia

1. Receba somente a pasta `Leticia` e este protocolo; não precisa acessar o projeto inteiro.
2. Leia os sete casos e preencha seu `respostas.csv` de forma independente.
3. Não consulte respostas de Andrew ou etiquetas automáticas. Registre dúvidas, inclusive dificuldades para ler as saídas Git.
4. Entregue uma cópia datada antes de discutir categorias. Casos bloqueados ou ambíguos podem ficar não determináveis.
5. Na reunião conjunta, explique suas evidências e ajude a melhorar as regras; não é preciso chegar a consenso artificial.

## Reprodução técnica

Gerador: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m8_audit_pilot.py`.

O gerador recusa saída já existente para não sobrescrever respostas. Não executar `clone_classify.py` para preparar o piloto. Não recriar pacotes após distribuir sem versionar e avisar ambos.

```powershell
python -B 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\m8_audit_pilot.py' --output 'C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot_v2' --cache 'C:\Users\andre\source\repos\msr-2027\m8-audit-cache' --clone
```

Os clones ficam fora do repositório de pesquisa. Saídas originais M8 e extrator não são modificados. Excluir as sete identidades SHA-256 do manifesto da futura amostra principal, documentando a população restante. Não aplicar ao piloto os pesos/tamanhos planejados para a amostra principal.
