# Planner da Lumi Core

## 1. Missão do Planner

O Planner é o componente conceitual da Lumi Core responsável por transformar uma solicitação em uma sequência de tarefas coerente com o objetivo identificado e com o contexto disponível.

Sua missão é tornar explícito o caminho necessário para alcançar um objetivo, organizando o trabalho antes da execução e permitindo que o Kernel coordene o fluxo de forma clara e rastreável.

## 2. Responsabilidades

O Planner é responsável por:

- analisar a solicitação e o objetivo apresentados pelo Kernel;
- decompor o objetivo em tarefas compreensíveis e coordenáveis;
- ordenar as tarefas conforme suas dependências;
- identificar informações, condições ou aprovações necessárias para o avanço do plano;
- considerar o contexto relevante disponibilizado pela Memory;
- apresentar ao Kernel uma sequência de tarefas adequada ao objetivo;
- permitir que o planejamento seja revisado quando o contexto ou os resultados do fluxo exigirem ajustes.

## 3. O que o Planner não faz

O Planner não executa tarefas.

O Planner não escolhe diretamente o executor final de uma tarefa. Essa escolha pertence ao Router.

O Planner também não coordena sozinho o fluxo geral, não substitui as decisões que exigem aprovação humana, não altera silenciosamente o objetivo recebido e não assume as responsabilidades próprias do Kernel, do Router, da Memory ou dos componentes executáveis.

## 4. Entrada do Planner

A entrada do Planner é uma solicitação contextualizada pelo Kernel. Ela pode incluir:

- o objetivo a ser alcançado;
- os limites e critérios aplicáveis;
- o contexto relevante recuperado da Memory;
- o estado atual do fluxo;
- resultados anteriores que possam exigir continuidade ou revisão do planejamento;
- necessidades de aprovação humana já identificadas.

A entrada descreve o que precisa ser planejado, sem determinar antecipadamente quem executará cada tarefa.

## 5. Saída do Planner

A saída do Planner é um plano composto por uma sequência de tarefas. O plano deve tornar claros, quando aplicável:

- o propósito de cada tarefa;
- a ordem esperada de realização;
- as dependências entre tarefas;
- as condições necessárias para prosseguir;
- os pontos que dependem de informação adicional ou aprovação humana;
- os resultados esperados de cada etapa.

O plano é entregue ao Kernel para coordenação. Ele não contém uma escolha definitiva do executor final, pois o Router realiza essa seleção para cada tarefa.

## 6. Relação com o Kernel

O Kernel coordena o fluxo geral da Lumi Core. Ele encaminha ao Planner a solicitação e o contexto necessários, recebe o plano produzido e conduz seu avanço.

Cabe ao Kernel decidir quando solicitar planejamento ou revisão do plano, encaminhar cada tarefa ao fluxo de roteamento, acompanhar os resultados e consolidar o estado geral. O Planner apoia essa coordenação ao estruturar o trabalho, mas não substitui o Kernel como responsável pelo fluxo.

## 7. Relação com o Router

O Planner define quais tarefas compõem o plano, mas não escolhe diretamente quem executará cada uma.

O Router recebe uma tarefa dentro do fluxo coordenado pelo Kernel e escolhe o componente executável adequado para realizá-la. Dessa forma, planejamento e roteamento permanecem responsabilidades distintas: o Planner organiza o trabalho e o Router seleciona o executor de cada tarefa.

## 8. Relação com a Memory

A Memory fornece contexto que pode influenciar o planejamento, como informações relevantes, decisões anteriores e estado conhecido do fluxo.

O Planner utiliza esse contexto para produzir ou revisar o plano, sem assumir a responsabilidade de armazenar, recuperar ou governar a memória. O Kernel coordena a relação entre planejamento e contexto e pode registrar informações relevantes produzidas durante o fluxo.

## 9. Fluxo básico de planejamento

1. O Kernel recebe uma solicitação e identifica o objetivo a ser coordenado.
2. O Kernel reúne o contexto relevante, incluindo informações disponibilizadas pela Memory.
3. O Kernel encaminha a solicitação contextualizada ao Planner.
4. O Planner analisa o objetivo, seus limites e as condições conhecidas.
5. O Planner transforma a solicitação em uma sequência ordenada de tarefas.
6. O Planner devolve o plano ao Kernel.
7. O Kernel conduz o plano e encaminha cada tarefa ao Router.
8. O Router escolhe quem executa cada tarefa.
9. O Kernel acompanha os resultados e, quando necessário, solicita ao Planner uma revisão do plano.

## 10. Evolução futura

O Planner poderá evoluir para representar dependências mais complexas, alternativas de planejamento, critérios de revisão, estimativas, riscos e pontos de aprovação.

Essas evoluções deverão preservar a separação de responsabilidades: o Planner transforma solicitações em tarefas, o Router escolhe os executores e o Kernel coordena o fluxo geral. Qualquer ampliação deverá ser orientada por decisões arquiteturais documentadas e aprovadas, sem antecipar interfaces, bibliotecas, modelos de inteligência artificial ou mecanismos de implementação.
