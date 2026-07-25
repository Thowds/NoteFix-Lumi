from lumi_core.agents.i_agent_registry import IAgentRegistry
from lumi_core.executables.echo_executable import EchoExecutable
from lumi_core.executables.i_executable import IExecutable
from lumi_core.tasks.i_task import ITask


class StaticRouter:
    """Seleciona o primeiro agente candidato ou utiliza o fallback."""

    def __init__(self, agent_registry: IAgentRegistry) -> None:
        self._agent_registry = agent_registry
        self._fallback = EchoExecutable()

    def route(self, task: ITask) -> IExecutable:
        candidates = self._agent_registry.get_candidates(task)
        if candidates:
            return candidates[0]

        return self._fallback
