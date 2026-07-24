from typing import Protocol

from lumi_core.executables.i_executable import IExecutable
from lumi_core.tasks.i_task import ITask


class IRouter(Protocol):
    """Define o contrato para direcionar tarefas ao executável apropriado."""

    def route(self, task: ITask) -> IExecutable:
        """Seleciona e retorna o componente capaz de executar uma tarefa."""
        ...
