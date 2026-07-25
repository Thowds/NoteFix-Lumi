# ST-0001 — Plan

## 1. Objetivo do Plan

O Plan representa conceitualmente o planejamento de um objetivo dentro da Lumi Core. Ele torna explícito o trabalho necessário para atender a uma solicitação e fornece ao Kernel uma visão organizada do fluxo a ser coordenado.

O Planner produz um Plan. Um Plan contém uma sequência ordenada de Tasks, organizada de acordo com o objetivo, as dependências conhecidas, os pontos de aprovação humana e os critérios de conclusão.

## 2. Responsabilidades

O Plan é responsável por representar:

- o objetivo que orienta o planejamento;
- a sequência ordenada de Tasks;
- as dependências entre as Tasks;
- o estado atual do planejamento;
- os pontos que exigem aprovação humana;
- os critérios que determinam sua conclusão;
- as falhas e impedimentos relevantes para a continuidade do fluxo.

O Plan oferece ao Kernel uma referência para acompanhar o progresso do objetivo. Ele não possui comportamento de execução ou roteamento.

## 3. Estrutura conceitual

Um Plan é composto conceitualmente por:

- um objetivo claramente delimitado;
- uma sequência ordenada de Tasks;
- relações de dependência entre as Tasks;
- pontos de aprovação humana, quando necessários;
- critérios de conclusão do plano;
- um estado que represente sua situação atual;
- informações sobre falhas, impedimentos ou necessidade de revisão.

Essa estrutura descreve as informações relevantes do domínio de planejamento sem estabelecer classes, interfaces, formatos de persistência ou mecanismos de implementação.

## 4. Relação entre Plan e Task

O Plan organiza Tasks como unidades individuais de trabalho necessárias para alcançar um objetivo. Cada Task deve possuir um propósito compreensível dentro do plano e contribuir para seus critérios de conclusão.

A ordem das Tasks expressa a sequência planejada, mas sua possibilidade de avanço também depende das relações de dependência, das aprovações exigidas e dos resultados obtidos.

O Kernel coordena a execução do Plan. Para isso, o Kernel envia cada Task individualmente ao Router. O Router escolhe um `IExecutable` para cada Task, preservando a separação entre planejamento, coordenação, roteamento e execução.

## 5. Estados possíveis de um plano

Conceitualmente, um Plan pode estar em um dos seguintes estados:

- **Proposto:** foi produzido pelo Planner, mas ainda não está pronto para ser conduzido pelo Kernel;
- **Pronto:** possui condições iniciais suficientes para que o Kernel comece a coordená-lo;
- **Em andamento:** possui Tasks sendo encaminhadas ou acompanhadas pelo Kernel;
- **Aguardando aprovação:** depende de uma decisão humana para continuar;
- **Impedido:** não pode avançar enquanto uma dependência, informação ou condição necessária não for resolvida;
- **Em revisão:** precisa ser reavaliado em razão de novos dados, resultados ou falhas;
- **Concluído:** todos os critérios de conclusão foram satisfeitos;
- **Falhou:** não foi possível satisfazer seus critérios de conclusão dentro das condições conhecidas;
- **Cancelado:** sua continuidade foi encerrada por uma decisão válida do fluxo.

Os estados descrevem a situação conceitual do Plan. A decisão de transição e a coordenação correspondente pertencem ao Kernel e às regras de fluxo que venham a ser aprovadas.

## 6. Dependências entre tarefas

Uma Task pode depender da conclusão, do resultado ou de uma condição produzida por outra Task. Essas dependências determinam quando uma Task está apta a ser encaminhada ao Router.

A sequência ordenada do Plan deve respeitar as dependências conhecidas. Quando uma dependência não estiver satisfeita, o Kernel não deve tratar a Task dependente como disponível para execução.

Dependências desconhecidas identificadas durante o fluxo podem exigir a revisão do Plan. A representação conceitual dessas relações não define algoritmos de ordenação, formatos ou mecanismos técnicos.

## 7. Pontos de aprovação humana

Um Plan pode indicar pontos em que a continuidade depende de aprovação humana. Esses pontos podem existir antes do início do plano, entre Tasks ou antes da aceitação de um resultado.

Ao alcançar um ponto de aprovação, o Kernel coordena a pausa do avanço afetado e solicita a decisão necessária. O Plan registra conceitualmente essa condição, mas não concede, presume ou substitui a aprovação humana.

Uma aprovação pode liberar a continuidade, exigir revisão ou determinar o encerramento do Plan, conforme a decisão recebida e os limites do objetivo.

## 8. Critérios de conclusão

Os critérios de conclusão definem as condições que precisam ser satisfeitas para considerar o objetivo do Plan alcançado. Eles devem ser claros o suficiente para permitir que o Kernel avalie o estado geral a partir dos resultados das Tasks.

Um Plan somente pode ser considerado concluído quando:

- as Tasks necessárias tiverem produzido os resultados esperados;
- as dependências relevantes tiverem sido satisfeitas;
- as aprovações humanas obrigatórias tiverem sido obtidas;
- não houver impedimento pendente que comprometa o objetivo;
- os critérios definidos para o objetivo tiverem sido atendidos.

A conclusão de todas as Tasks previstas não implica, por si só, a conclusão do Plan quando seus critérios gerais ainda não tiverem sido satisfeitos.

## 9. Tratamento conceitual de falhas

Uma falha em uma Task não determina automaticamente a falha definitiva do Plan. O Kernel avalia o impacto do resultado no fluxo e pode solicitar a revisão do planejamento quando houver possibilidade de continuidade.

Conceitualmente, uma falha pode:

- impedir temporariamente Tasks dependentes;
- exigir nova informação ou aprovação humana;
- provocar a revisão da sequência ou das condições do Plan;
- tornar os critérios de conclusão inalcançáveis;
- levar o Plan ao estado de falha ou cancelamento.

O Plan representa a ocorrência e o impacto relevante da falha, mas não executa recuperação, repetição, compensação ou replanejamento por conta própria.

## 10. Limites de responsabilidade

O Plan não executa tarefas e não seleciona executores.

O Plan não acessa diretamente Memory, Agents ou Skills. Qualquer contexto necessário ao planejamento é coordenado pelo Kernel e fornecido ao Planner dentro do fluxo apropriado.

O Plan também não:

- envia Tasks diretamente ao Router;
- escolhe ou aciona um `IExecutable`;
- coordena seu próprio avanço;
- altera seu objetivo por iniciativa própria;
- concede aprovações humanas;
- armazena ou recupera memória;
- substitui o Planner na produção ou revisão do planejamento.

O Kernel coordena a execução do Plan e envia cada Task individualmente ao Router. O Router escolhe um `IExecutable` para cada Task. Essas responsabilidades permanecem separadas e os contratos existentes não são alterados por esta especificação.
