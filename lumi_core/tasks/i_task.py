from typing import Any, Mapping, Protocol


class ITask(Protocol):
    """Define uma tarefa que pode ser coordenada pela Lumi Core."""

    @property
    def identifier(self) -> str:
        """Retorna o identificador único da tarefa."""
        ...

    @property
    def objective(self) -> str:
        """Retorna o objetivo que deve ser alcançado."""
        ...

    @property
    def context(self) -> Mapping[str, Any]:
        """Retorna o contexto associado à execução da tarefa."""
        ...
