from lumi_core.agents.text_agent import TextAgent
from lumi_core.executables.echo_executable import EchoExecutable
from lumi_core.executables.i_executable import IExecutable
from lumi_core.tasks.i_task import ITask


class StaticRouter:
    """Direciona tarefas textuais e mantém um executável de fallback."""

    def __init__(self) -> None:
        self._text_agent = TextAgent()
        self._fallback = EchoExecutable()

    def route(self, task: ITask) -> IExecutable:
        if self._text_agent.can_execute(task):
            return self._text_agent

        return self._fallback
