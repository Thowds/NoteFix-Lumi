from typing import Any, Mapping

from lumi_core.planning.plan import Plan
from lumi_core.tasks.task import Task


class SimplePlanner:
    """Cria um plano mínimo com uma tarefa a partir de uma solicitação."""

    def create_plan(self, request: Mapping[str, Any]) -> Plan:
        objective = request.get("objective")
        if not isinstance(objective, str) or not objective.strip():
            raise ValueError("request must contain a non-empty objective")

        context = {
            key: value
            for key, value in request.items()
            if key != "objective"
        }
        task = Task(
            identifier="task-1",
            objective=objective,
            context=context,
        )

        return Plan(objective=objective, tasks=[task])
