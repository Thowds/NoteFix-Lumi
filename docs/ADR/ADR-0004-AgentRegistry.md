# ADR-0004 — AgentRegistry

## Contexto

A Lumi Core precisa disponibilizar agentes com capacidades distintas para o
roteamento de `Tasks`. À medida que agentes como `TextAgent`, `CodexAgent` e
`GitAgent` forem adicionados, fazer o Router conhecer cada implementação
concreta aumentaria seu acoplamento e exigiria alterações recorrentes em sua
lógica.

Também é necessário separar a descoberta de agentes compatíveis da seleção
final do executor. Sem essa separação, um catálogo de agentes poderia assumir
indevidamente responsabilidades de roteamento ou execução.

## Decisão

`AgentRegistry` será a abstração responsável por manter os agentes disponíveis
e identificar quais deles podem executar uma `Task`.

O Registry consultará a capacidade dos agentes registrados e retornará os
candidatos compatíveis. Ele não executará `Tasks`, não escolherá o agente final
e não substituirá o Router.

O Router continuará responsável pela seleção final entre os candidatos e não
deverá conhecer agentes concretos. Agentes futuros, como `CodexAgent` e
`GitAgent`, poderão ser adicionados ao Registry sem exigir alterações no
Router.

## Motivo

A separação reduz o acoplamento do Router às implementações concretas e mantém
distintas as responsabilidades de registro, identificação de capacidades,
seleção final e execução.

O Registry cria um ponto de extensão simples para a inclusão de novos agentes,
enquanto o Router preserva a autoridade sobre a decisão de roteamento.

## Consequências

- O sistema passa a possuir uma abstração específica para consultar agentes
  compatíveis com uma `Task`.
- Implementações do Registry deverão manter agentes disponíveis e consultar
  `can_execute` sem executar a `Task`.
- Uma consulta poderá retornar nenhum, um ou vários candidatos.
- A existência de candidatos não determina qual agente será selecionado.
- O Router continuará responsável pela seleção final.
- O Router não deverá depender de classes concretas de agentes.
- Novos agentes poderão ser fornecidos ao Registry sem alterar o Router.
- A integração do Registry com implementações de Router ocorrerá em etapa
  própria.

## Alternativas consideradas

- Fazer o Router manter diretamente a lista de agentes concretos. Essa
  alternativa foi descartada por aumentar o acoplamento e exigir mudanças no
  Router a cada novo agente.
- Fazer o Registry selecionar o agente final. Essa alternativa foi descartada
  porque transferiria para o Registry uma responsabilidade do Router.
- Fazer o Registry executar a `Task`. Essa alternativa foi descartada porque
  misturaria registro, descoberta e execução.
- Usar um registro global e mutável. Essa alternativa foi descartada por criar
  estado compartilhado implícito e reduzir a previsibilidade da composição.

## Status

Aprovada.
