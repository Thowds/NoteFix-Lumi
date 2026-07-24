from typing import Any, Protocol

from lumi_core.tasks.i_task import ITask


class IExecutable(Protocol):
    """Define o contrato comum para componentes que executam tarefas."""

    def can_execute(self, task: ITask) -> bool:
        """Indica se o componente pode executar a tarefa informada."""
        ...

    def execute(self, task: ITask) -> Any:
        """Executa uma tarefa e retorna o resultado produzido."""
        ...
