from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Mapping


@dataclass(frozen=True)
class Task:
    """Representa uma unidade concreta de trabalho da Lumi Core."""

    identifier: str
    objective: str
    context: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "context",
            MappingProxyType(dict(self.context)),
        )
