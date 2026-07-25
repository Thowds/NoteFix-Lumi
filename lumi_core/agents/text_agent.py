from typing import Any

from lumi_core.tasks.i_task import ITask


class TextAgent:
    """Executa operações locais e determinísticas sobre texto."""

    _SUPPORTED_OPERATIONS = frozenset(
        {
            "uppercase",
            "lowercase",
            "word_count",
            "reverse",
        }
    )

    def can_execute(self, task: ITask) -> bool:
        operation = task.context.get("operation")
        return (
            isinstance(operation, str)
            and operation in self._SUPPORTED_OPERATIONS
        )

    def execute(self, task: ITask) -> Any:
        operation = task.context.get("operation")
        if (
            not isinstance(operation, str)
            or operation not in self._SUPPORTED_OPERATIONS
        ):
            raise ValueError(
                f"unsupported text operation: {operation!r}"
            )

        if "text" not in task.context:
            raise ValueError("task context must contain 'text'")

        text = task.context["text"]
        if not isinstance(text, str):
            raise TypeError("task context 'text' must be a string")

        if operation == "uppercase":
            return text.upper()
        if operation == "lowercase":
            return text.lower()
        if operation == "word_count":
            return len(text.split())

        return text[::-1]
