# Piloto M8 — manifestações, retificações e adjudicação

**Registro documental:** 15/11/2026. **Estado:** P06/P07 adjudicados; piloto encerrado como desenvolvimento do instrumento. Não haverá nova auditoria humana no escopo do short para revisão em 24/11/2026.

## Origem e sequência dos registros

Manifestações atribuídas a Andrew Paes e Leticia Batista, fornecidas pelo responsável pelo estudo na conversa, com confirmação e data declaradas nos respectivos textos. Registro por transcrição, não por preenchimento direto dos participantes no repositório. As confirmações posteriores de proveniência também foram transmitidas pelo responsável pelo estudo; não são uma verificação independente pelo agente.

Raiz: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`.

- Parecer técnico submetido: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_pilot_parecer_tecnico_v2.md`.
- Protocolo operacional resultante: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\docs\m8_audit_pilot.md`, revisão 1.2.
- Formulários originais: `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot_v2\Andrew\respostas_Andrew.csv` e `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge\data\m8_audit_pilot_v2\Leticia\respostas_Leticia.csv`.

## Manifestações recebidas — transcrição

Os textos abaixo preservam inclusive pendências existentes na mensagem original. A seção de retificações posterior resolve essas pendências sem modificar silenciosamente a fonte.

### Andrew

```text
Manifestação de Andrew — parecer técnico P06/P07, versão 2
Rodada de referência: 15/11/2026
Material analisado: primeira versão, primeira numeração (P01–P07).
Evidências referenciadas na reconciliação: pacote v2.
Estado do documento: confirmado.
P06 — packages/shared/src/resolve-jiti.ts
Posição redigida: aprovo a regra proposta, com ressalva sobre recriações e trajetórias conflitantes.
Categoria após o esclarecimento: deleted_before_anchor.
Suficiência da evidência: sim, no escopo do histórico recuperado.
Evidências: v2 — E014, E016 e E018.

A renomeação de entrada indica como o arquivo passou a ter o nome examinado; ela não explica sua ausência na árvore da âncora. A exclusão posterior, cuja relação de ancestralidade está registrada, é o evento relevante para essa ausência. Não adotaria uma prioridade automática da exclusão: se houver recriação posterior ou outra trajetória incompatível, o caso precisa ser revisto.
P07 — src/lib/integrations/openclaw-legacy.js
Posição redigida: aprovo a inclusão do commit-âncora no alcance da regra.
Categoria após o esclarecimento: deleted_before_anchor.
Suficiência da evidência: sim para o evento observado e a ausência na árvore da âncora.
Evidências: v2 — E014, E016 e E017.

A exclusão ocorre na própria âncora. A dúvida original era terminológica: before poderia indicar remoção estritamente anterior ao commit examinado. A definição operacional “removido até a âncora, inclusive” cobre o caso sem ampliar a taxonomia. Comparar um commit consigo mesmo confirma uma relação reflexiva de ancestralidade, não anterioridade estrita.
Proveniência da avaliação original
- Pacote e numeração: primeira versão, primeira numeração, conforme informado para esta rodada.
- Conhecimento prévio dos casos: não confirmado.
- Conhecimento prévio das etiquetas automáticas: não confirmado.
- Consulta aos julgamentos do outro avaliador antes da entrega: não confirmada.
- Assistência durante o preenchimento original: não confirmada.
- Assistência informada na revisão posterior: ChatGPT 6.1 Sol, para localizar inconsistências.
Preservação: o CSV original não é alterado por este documento.

Confirmação do participante e data efetiva: Andrew Paes, 15/11/2026
```

### Letícia

```text
Manifestação de Letícia — parecer técnico P06/P07, versão 2
Rodada de referência: 15/11/2026
Material analisado: primeira versão, primeira numeração (P01–P07), conforme informado para a rodada.
Evidências referenciadas na reconciliação: pacote v2.
Estado do documento: confirmado.
P06 — packages/shared/src/resolve-jiti.ts
Posição redigida: aprovo a regra proposta, desde que explicite as limitações da trajetória recuperada.
Categoria após o esclarecimento: deleted_before_anchor.
Suficiência da evidência: sim, restrita às referências disponibilizadas.
Evidências: v2 — E014, E016 e E018.

Minha classificação inicial como nao_determinavel estava relacionada à coexistência de renomeação e exclusão e à falta de um critério claro para interpretar esses eventos. A renomeação foi de entrada; por isso, não demonstra que o caminho deixou de existir por ter sido renomeado para outro nome. A exclusão posterior explica a ausência, considerando a ancestralidade registrada. A regra deve ressalvar recriações e trajetórias conflitantes para permanecer reproduzível.
P07 — src/lib/integrations/openclaw-legacy.js
Posição redigida: aprovo a redação “removido até a âncora, inclusive”.
Categoria após o esclarecimento: deleted_before_anchor.
Suficiência da evidência: sim para a remoção registrada; a dúvida restante era de definição.
Evidências: v2 — E014, E016 e E017.

A evidência aponta uma exclusão no commit-âncora. Eu havia mantido nao_determinavel por não estar claro se deleted_before_anchor incluía o próprio commit observado. A definição revista resolve essa fronteira temporal. Os resultados de comparação da âncora consigo mesma não demonstram exclusão anterior, mas são compatíveis com a inclusão explícita da âncora na regra. Não vejo necessidade de criar outra categoria para esse caso.
Proveniência da avaliação original
- Pacote e numeração: primeira versão, primeira numeração, conforme informado para esta rodada; confirmação individual pendente.
- Conhecimento prévio dos casos: não confirmado.
- Conhecimento prévio das etiquetas automáticas: não confirmado.
- Consulta aos julgamentos do outro avaliador antes da entrega: não confirmada.
- Assistência durante o preenchimento original: não confirmada.
- Assistência informada na revisão posterior: ChatGPT 6.1 Sol, para localizar inconsistências.
Preservação: o CSV original não é alterado por este documento.

Confirmação da participante e data efetiva: Leticia Batista, 15/11/2026
```

## Retificações e confirmações posteriores — estado vigente

O responsável pelo estudo esclareceu os itens abaixo depois de fornecer as manifestações. A sequência é preservada; não se atribui um horário à confirmação nem se afirma que ela antecedeu as avaliações.

| Item | Registro vigente |
|---|---|
| Data de preenchimento de Letícia | **15/11/2026**, não 16/11/2026, conforme correção informada. Os timestamps originais permanecem no CSV; não há novo horário UTC nem duração recalculada. |
| Pacote consultado por Andrew e Letícia | **Confirmado:** primeira versão, primeira numeração. A pendência individual de Letícia na transcrição acima está resolvida por esta confirmação posterior. |
| Conhecimento prévio específico dos casos | Ambos declaram **não ter tido**. |
| Acesso às etiquetas automáticas antes da entrega | Ambos declaram **não ter acessado**. |
| Consulta às respostas do outro antes da entrega | Ambos declaram **não ter consultado**. |
| Assistência de IA no preenchimento original | Ambos declaram **não ter utilizado**. |
| Assistência posterior | Somente revisão posterior para correção gramatical, formatação e validação de coerência textual. “ChatGPT 6.1 Sol” é a identificação informada, não uma versão verificada pelo agente. |

Perfis informados: Andrew — desenvolvedor sênior, com experiência em Git e revisão de código; Letícia — mestranda em Ciência da Computação, com experiência predominantemente acadêmica e familiaridade com GitHub. Esses perfis não substituem as declarações específicas acima. A organização documental pelo agente é separada da assistência declarada pelos participantes.

## Decisões adotadas pelo estudo

**Data declarada das manifestações:** 15/11/2026. **Adoção documental:** 15/11/2026, nesta atualização aprovada pelo responsável pelo estudo. Não há horários informados. Ambos aprovam as regras do parecer v2, incorporadas na revisão operacional 1.2.

| Caso | Andrew após esclarecimento | Letícia após esclarecimento | Decisão e evidências v2 |
|---|---|---|---|
| P06 | `deleted_before_anchor`; suficiência `sim`, no histórico recuperado | `deleted_before_anchor`; suficiência `sim`, nas referências disponibilizadas | `deleted_before_anchor`; E014, E016, E018. Renomeação de entrada não explica a ausência final; exclusão posterior explica, ressalvadas recriações e trajetórias conflitantes não resolvidas. |
| P07 | `deleted_before_anchor`; suficiência `sim` | `deleted_before_anchor`; suficiência `sim` | `deleted_before_anchor`; E014, E016, E017. Removido até a âncora, inclusive; igualdade não significa anterioridade estrita. |
| P03 | Julgamento original preservado | Julgamento original preservado | `nao_determinavel`: âncora indisponível; não houve evidência nova que resolvesse o impedimento. |

Nenhuma categoria automática, dossiê ou resposta original foi substituída. Os IDs v2 acima identificam as evidências da reconciliação, não renumeram as citações originais.

## Encerramento e escopo do short

Piloto encerrado como treinamento intencional e desenvolvimento do instrumento: rastreabilidade documentada, regras P06/P07 aprovadas, P03 mantido desconhecido, revisão operacional 1.2 congelada e originais preservados. Não calcular precisão, kappa ou intervalos de desempenho a partir desses sete casos.

A decisão de escopo é **RQ1 central e RQ2 descritiva das categorias atribuídas pelo procedimento**, sem nova auditoria humana nesta entrega. Não haverá sorteio ou compromisso de 80 casos. Avaliação humana em casos novos fica como trabalho futuro, sem tamanho prometido. Isso não valida o classificador nem altera suas saídas históricas.