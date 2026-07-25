from typing import Protocol, Sequence

from lumi_core.agents.i_agent import IAgent
from lumi_core.tasks.i_task import ITask


class IAgentRegistry(Protocol):
    """Define a consulta de agentes compatíveis com uma tarefa."""

    def get_candidates(self, task: ITask) -> Sequence[IAgent]:
        """Retorna os agentes capazes de executar a tarefa."""
        ...
