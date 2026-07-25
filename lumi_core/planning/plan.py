from dataclasses import dataclass
from typing import Sequence

from lumi_core.tasks.task import Task


@dataclass(frozen=True)
class Plan:
    """Representa um objetivo e sua sequência ordenada de tarefas."""

    objective: str
    tasks: Sequence[Task]

    def __post_init__(self) -> None:
        object.__setattr__(self, "tasks", tuple(self.tasks))
