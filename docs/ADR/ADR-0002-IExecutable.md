# ADR-0002 — Abstração IExecutable

## Contexto

A Lumi Core precisa coordenar diferentes componentes capazes de executar tarefas. Agentes e habilidades possuem essa capacidade em comum, mas representam papéis distintos dentro do sistema.

Vincular o roteamento exclusivamente a agentes limitaria os tipos de componentes que poderiam receber uma tarefa. Além disso, manter o mesmo contrato de execução separadamente em cada tipo criaria duplicação.

## Decisão

`IExecutable` será o contrato comum para qualquer componente capaz de executar uma tarefa. O contrato define a capacidade de verificar se uma tarefa pode ser executada e de realizar sua execução.

`IAgent` e `ISkill` herdam de `IExecutable`. O `IRouter` retorna `IExecutable`, permitindo que o destino de uma tarefa seja qualquer componente compatível com esse contrato.

`ITask` pertence ao domínio `tasks`, e não ao Kernel, pois representa a unidade de trabalho compartilhada pelos componentes executáveis e pelo roteador.

## Motivo

A abstração concentra em um único contrato o comportamento comum de execução, elimina duplicação entre agentes e habilidades e reduz o acoplamento do roteador a um tipo especializado.

Essa separação também permite a expansão futura com novos tipos de componentes executáveis, sem exigir que sejam tratados como agentes ou habilidades.

## Consequências

- Agentes e habilidades devem cumprir o contrato definido por `IExecutable`.
- O roteador passa a depender da abstração comum, em vez de depender diretamente de `IAgent`.
- Novos tipos de executáveis podem ser adicionados sem alterar o contrato do roteador.
- As tarefas passam a ter um domínio próprio e compartilhado.
- A arquitetura ganha uma abstração adicional que deve permanecer limitada às capacidades comuns de execução.

## Alternativas consideradas

- Manter contratos de execução duplicados em `IAgent` e `ISkill`. Essa alternativa foi descartada por aumentar a duplicação e dificultar a evolução consistente.
- Fazer o `IRouter` retornar somente `IAgent`. Essa alternativa foi descartada por restringir o roteamento e aumentar o acoplamento.
- Manter `ITask` no Kernel. Essa alternativa foi descartada porque tarefas constituem um domínio compartilhado e não uma responsabilidade exclusiva do núcleo.

## Status

Aprovada.
