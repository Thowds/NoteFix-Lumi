from typing import Any, Protocol


class IMemory(Protocol):
    """Define o contrato para armazenar e recuperar informações."""

    def store(self, key: str, value: Any) -> None:
        """Armazena um valor associado a uma chave."""
        ...

    def retrieve(self, key: str) -> Any | None:
        """Recupera o valor associado a uma chave, quando existente."""
        ...
