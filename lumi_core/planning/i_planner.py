from typing import Any, Mapping, Protocol

from lumi_core.planning.plan import Plan


class IPlanner(Protocol):
    """Define o contrato para transformar solicitações contextualizadas em planos."""

    def create_plan(self, request: Mapping[str, Any]) -> Plan:
        """Produz um plano sem executar tarefas ou selecionar executores."""
        ...
