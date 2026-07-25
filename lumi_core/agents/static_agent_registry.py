from typing import Sequence

from lumi_core.agents.i_agent import IAgent
from lumi_core.tasks.i_task import ITask


class StaticAgentRegistry:
    """Mantém uma coleção imutável de agentes disponíveis."""

    def __init__(self, agents: Sequence[IAgent]) -> None:
        self._agents = tuple(agents)

    def get_candidates(self, task: ITask) -> Sequence[IAgent]:
        return tuple(
            agent
            for agent in self._agents
            if agent.can_execute(task)
        )
