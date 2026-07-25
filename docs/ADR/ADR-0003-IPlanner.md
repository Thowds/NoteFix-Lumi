# ADR-0003 — Contrato IPlanner

## Contexto

A Lumi Core precisa transformar solicitações contextualizadas em planos antes de coordenar a execução das tarefas. A arquitetura conceitual já atribui essa responsabilidade ao Planner e define o `Plan` como uma sequência ordenada de `Tasks`.

Sem um contrato comum de planejamento, o Kernel ficaria acoplado a uma implementação específica ou precisaria assumir a responsabilidade de produzir planos. Isso dificultaria a substituição e a evolução das estratégias de planejamento e reduziria a separação entre planejamento, coordenação, roteamento e execução.

## Decisão

`IPlanner` será o contrato comum para implementações de planejamento da Lumi Core. O Planner transforma uma solicitação contextualizada em um `Plan`.

O Kernel dependerá de `IPlanner` por injeção de dependência. Dessa forma, o Kernel poderá solicitar a produção de um plano sem conhecer a estratégia concreta utilizada.

Implementações futuras podem incluir `SimplePlanner`, `LLMPlanner` e outras estratégias, desde que respeitem o contrato e os limites arquiteturais estabelecidos.

`IPlanner` não executa `Tasks` e não escolhe `IExecutable`. O Router continua responsável por escolher o executor de cada `Task`.

Esta decisão define apenas a responsabilidade e a relação arquitetural do contrato. A interface e suas implementações serão especificadas e criadas em etapa posterior.

## Motivo

A introdução de `IPlanner` reduz o acoplamento do Kernel a estratégias concretas de planejamento e preserva a responsabilidade do Planner de transformar solicitações contextualizadas em planos.

O contrato permitirá que diferentes estratégias de planejamento sejam utilizadas ou substituídas sem transferir ao Kernel a lógica de criação do `Plan`. Também mantém explícita a separação entre:

- o Planner, que produz o `Plan`;
- o Kernel, que coordena o fluxo geral e a execução do `Plan`;
- o Router, que escolhe o `IExecutable` para cada `Task`;
- o `IExecutable`, que executa a `Task` recebida.

## Consequências

- Implementações de planejamento deverão cumprir o contrato `IPlanner`.
- O Kernel passará a receber uma implementação de `IPlanner` por injeção de dependência quando o contrato for implementado.
- O Kernel permanecerá responsável pela coordenação do fluxo e não incorporará a estratégia concreta de planejamento.
- Estratégias como `SimplePlanner`, `LLMPlanner` e outras poderão coexistir ou ser substituídas.
- `IPlanner` permanecerá limitado à transformação de uma solicitação contextualizada em um `Plan`.
- A execução de `Tasks` continuará fora do Planner.
- A seleção de um `IExecutable` continuará sendo responsabilidade do Router.
- A arquitetura ganhará um novo contrato, aumentando a flexibilidade e adicionando um ponto de abstração que deverá permanecer pequeno e bem delimitado.
- Os contratos existentes não são alterados por esta decisão.

## Alternativas consideradas

- Fazer o Kernel produzir diretamente o `Plan`. Essa alternativa foi descartada porque mistura planejamento com coordenação e aumenta as responsabilidades do Kernel.
- Fazer o Kernel depender de uma implementação concreta, como `SimplePlanner`. Essa alternativa foi descartada por aumentar o acoplamento e dificultar a substituição da estratégia de planejamento.
- Permitir que o Planner também escolha o `IExecutable`. Essa alternativa foi descartada porque mistura planejamento com roteamento e invade a responsabilidade do Router.
- Permitir que o Planner execute as `Tasks` do plano. Essa alternativa foi descartada porque mistura planejamento com execução e rompe a separação de responsabilidades definida para a Lumi Core.
- Adiar a definição de um contrato comum até existir mais de uma implementação. Essa alternativa foi descartada porque a dependência abstrata do Kernel e os limites do planejamento já constituem uma decisão arquitetural necessária.

## Status

Aprovada.
