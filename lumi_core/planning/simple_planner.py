from lumi_core.planning.plan import Plan
from lumi_core.request.request import Request
from lumi_core.tasks.task import Task


class SimplePlanner:
    """Cria um plano mínimo com uma tarefa a partir de uma solicitação."""

    def create_plan(self, request: Request) -> Plan:
        objective = request.objective
        if not isinstance(objective, str) or not objective.strip():
            raise ValueError("request must contain a non-empty objective")

        task = Task(
            identifier="task-1",
            objective=objective,
            context=request.context,
        )

        return Plan(objective=objective, tasks=[task])
