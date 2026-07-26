# ADR-0005 — CodexAgent

## Contexto

A Lumi Core precisa representar o Codex como um agente especializado em
atividades de desenvolvimento. A integração direta com o Codex CLI envolve
riscos de alteração do projeto, execução de comandos e ações sobre o
repositório remoto, portanto sua primeira versão precisa possuir limites
explícitos e tecnicamente impostos.

O agente também deve respeitar a autoridade arquitetural da Lumi e as
instruções vigentes do projeto, sem criar requisitos ou ampliar o escopo da
tarefa recebida.

## Decisão

`CodexAgent` adaptará o Codex CLI ao contrato `IAgent`.

O agente aceitará somente tarefas explicitamente direcionadas ao Codex por
`agent = "codex"` e limitadas ao modo `plan`. Essa identificação representa
uma solicitação de desenvolvimento em modo de planejamento.

A execução inicial será não interativa, somente leitura e voltada à análise e
ao planejamento. O Codex CLI será executado com sandbox `read-only`, sem
aprovações interativas e sem persistência da sessão.

Nesta versão, o `CodexAgent`:

- não poderá editar arquivos;
- não poderá executar comandos destrutivos;
- não poderá fazer commit ou push;
- não decidirá arquitetura;
- não criará requisitos;
- deverá respeitar `AGENTS.md` e a documentação do projeto.

Toda futura permissão de escrita exigirá uma decisão arquitetural separada e
aprovada.

## Motivo

O adaptador permite que a Lumi Core trate o Codex por meio do contrato comum de
agentes, preservando a separação entre coordenação e execução especializada.

Os limites de modo, sandbox e instruções reduzem o risco da primeira integração
e mantêm a Lumi como autoridade sobre arquitetura, requisitos e ampliação de
escopo.

## Consequências

- Tarefas destinadas ao Codex deverão declarar explicitamente o agente e o
  modo de planejamento.
- A primeira versão produzirá somente análise e planejamento.
- A execução ocorrerá de forma não interativa e com timeout.
- Saída padrão, saída de erro e código de retorno serão disponibilizados ao
  chamador.
- A indisponibilidade do Codex CLI e timeouts serão comunicados com erros
  claros.
- O agente não será integrado ao Registry ou ao fluxo principal nesta etapa.
- Capacidades de escrita, commit ou push permanecerão indisponíveis.

## Alternativas consideradas

- Executar o Codex CLI com permissão de escrita. Essa alternativa foi
  descartada porque ampliaria o risco antes de uma decisão arquitetural
  específica.
- Usar `shell=True`. Essa alternativa foi descartada para evitar interpretação
  do prompt ou dos argumentos pelo shell.
- Aceitar tarefas genéricas sem identificação explícita. Essa alternativa foi
  descartada para impedir o acionamento acidental do agente.
- Permitir que o Codex defina arquitetura ou requisitos. Essa alternativa foi
  descartada porque essas decisões pertencem à Lumi e ao fluxo de aprovação do
  projeto.
- Integrar diretamente ao Registry ou ao fluxo principal. Essa alternativa foi
  adiada para manter esta etapa pequena, isolada e verificável.

## Status

Aprovada.
