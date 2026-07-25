from lumi_core.tasks.i_task import ITask


class EchoExecutable:
    """Executa localmente qualquer tarefa válida para fins de demonstração."""

    def can_execute(self, task: ITask) -> bool:
        return True

    def execute(self, task: ITask) -> str:
        return (
            f"Tarefa {task.identifier} executada com o objetivo: "
            f"{task.objective}"
        )
