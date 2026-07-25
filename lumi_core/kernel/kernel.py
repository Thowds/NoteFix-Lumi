from typing import Any

from lumi_core.planning.plan import Plan
from lumi_core.router.i_router import IRouter


class Kernel:
    """Coordena o roteamento e a execução ordenada de um plano."""

    def __init__(self, router: IRouter) -> None:
        self._router = router

    def execute(self, plan: Plan) -> list[Any]:
        results: list[Any] = []

        for task in plan.tasks:
            executable = self._router.route(task)
            results.append(executable.execute(task))

        return results
