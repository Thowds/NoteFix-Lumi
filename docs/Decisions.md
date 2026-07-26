# Decisões Técnicas do LumiOS

Este documento registrará as decisões técnicas e arquiteturais importantes do LumiOS, incluindo seus motivos e impactos.

## Índice de ADRs

- [ADR-0002 — Abstração IExecutable](ADR/ADR-0002-IExecutable.md)
- [ADR-0003 — Contrato IPlanner](ADR/ADR-0003-IPlanner.md)
- [ADR-0004 — AgentRegistry](ADR/ADR-0004-AgentRegistry.md)
- [ADR-0005 — CodexAgent](ADR/ADR-0005-CodexAgent.md)

## Registro de decisões

### Decisão 001 — Início do desenvolvimento pela Lumi Core

**Decisão:** O desenvolvimento do LumiOS começará pela Lumi Core.

**Motivo:** A Lumi Core é o orquestrador central do sistema e estabelece o fluxo necessário para receber solicitações, interpretar objetivos e coordenar os demais componentes.

**Consequências:** A primeira etapa do projeto será concentrada na definição e no protótipo da Lumi Core. Os demais componentes serão integrados progressivamente a partir das responsabilidades e dos fluxos estabelecidos por esse núcleo.

**Status:** Aprovada.
