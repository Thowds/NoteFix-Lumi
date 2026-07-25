import unittest

from lumi_core.agents.text_agent import TextAgent
from lumi_core.executables.echo_executable import EchoExecutable
from lumi_core.router.static_router import StaticRouter
from lumi_core.tasks.task import Task


class StaticRouterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.router = StaticRouter()

    def test_returns_text_agent_for_supported_operations(self) -> None:
        operations = (
            "uppercase",
            "lowercase",
            "word_count",
            "reverse",
        )

        for operation in operations:
            with self.subTest(operation=operation):
                task = Task(
                    identifier="task-1",
                    objective="Transformar texto",
                    context={
                        "operation": operation,
                        "text": "Lumi Core",
                    },
                )

                self.assertIsInstance(
                    self.router.route(task),
                    TextAgent,
                )

    def test_returns_echo_executable_for_unknown_operation(self) -> None:
        task = Task(
            identifier="task-1",
            objective="Operação desconhecida",
            context={
                "operation": "unknown",
                "text": "Lumi Core",
            },
        )

        self.assertIsInstance(
            self.router.route(task),
            EchoExecutable,
        )

    def test_returns_echo_executable_when_operation_is_missing(self) -> None:
        task = Task(
            identifier="task-1",
            objective="Sem operação",
            context={"text": "Lumi Core"},
        )

        self.assertIsInstance(
            self.router.route(task),
            EchoExecutable,
        )


if __name__ == "__main__":
    unittest.main()
