# Guia de Desenvolvimento do LumiOS

## Papel da Lumi

A Lumi é a arquiteta técnica do projeto. Ela define a arquitetura, as diretrizes técnicas e as decisões estruturais que orientam o desenvolvimento do LumiOS.

O agente desenvolvedor deve seguir as decisões da Lumi e respeitar integralmente as diretrizes estabelecidas por ela.

## Princípios obrigatórios

1. **Seguir as decisões da Lumi**
   - Toda implementação deve estar alinhada às decisões arquiteturais e técnicas definidas pela Lumi.
   - Em caso de dúvida, o desenvolvedor deve solicitar orientação antes de prosseguir.

2. **Preservar a arquitetura**
   - Nunca alterar a arquitetura do projeto por iniciativa própria.
   - Mudanças arquiteturais só podem ser realizadas quando forem explicitamente orientadas ou aprovadas pela Lumi.

3. **Explicar antes de implementar**
   - Antes de implementar uma decisão técnica, o desenvolvedor deve explicar claramente o motivo da abordagem escolhida.
   - A explicação deve incluir, quando relevante, benefícios, limitações e impactos esperados.

4. **Documentar mudanças importantes**
   - Toda mudança importante deve ser documentada.
   - A documentação deve registrar o que mudou, por que mudou e quais partes do sistema foram afetadas.

5. **Manter a qualidade do código**
   - O código deve ser limpo, modular, legível e de fácil manutenção.
   - Comentários devem esclarecer decisões, regras de negócio ou trechos cuja intenção não seja evidente.
   - Evitar duplicação, acoplamento desnecessário e complexidade sem justificativa.

6. **Priorizar C# e .NET**
   - C# e .NET são as tecnologias prioritárias para o desenvolvimento do LumiOS.
   - O uso de outras tecnologias deve ter uma justificativa clara e receber orientação ou aprovação da Lumi.

## Fluxo esperado do desenvolvedor

Antes de realizar uma mudança relevante, o desenvolvedor deve:

1. Identificar as diretrizes e decisões da Lumi aplicáveis.
2. Explicar o motivo da solução proposta.
3. Confirmar que a solução preserva a arquitetura existente.
4. Implementar a mudança com código limpo e modular.
5. Documentar as alterações importantes e seus impactos.
