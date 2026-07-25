import unittest

from lumi_core.agents.i_agent import IAgent
from lumi_core.agents.text_agent import TextAgent
from lumi_core.executables.i_executable import IExecutable
from lumi_core.tasks.task import Task


class TextAgentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent: IAgent = TextAgent()
        self.executable: IExecutable = self.agent

    def create_task(
        self,
        operation: str,
        text: str = "Lumi Core",
    ) -> Task:
        return Task(
            identifier="task-1",
            objective="Transformar texto",
            context={
                "operation": operation,
                "text": text,
            },
        )

    def test_can_execute_supported_operations(self) -> None:
        operations = (
            "uppercase",
            "lowercase",
            "word_count",
            "reverse",
        )

        for operation in operations:
            with self.subTest(operation=operation):
                self.assertTrue(
                    self.executable.can_execute(
                        self.create_task(operation)
                    )
                )

    def test_rejects_unknown_operation(self) -> None:
        task = self.create_task("unknown")

        self.assertFalse(self.executable.can_execute(task))
        with self.assertRaisesRegex(
            ValueError,
            "unsupported text operation",
        ):
            self.executable.execute(task)

    def test_uppercase(self) -> None:
        result = self.executable.execute(
            self.create_task("uppercase", "Lumi Core")
        )

        self.assertEqual(result, "LUMI CORE")

    def test_lowercase(self) -> None:
        result = self.executable.execute(
            self.create_task("lowercase", "Lumi Core")
        )

        self.assertEqual(result, "lumi core")

    def test_word_count(self) -> None:
        result = self.executable.execute(
            self.create_task("word_count", "Lumi Core local")
        )

        self.assertEqual(result, 3)

    def test_reverse(self) -> None:
        result = self.executable.execute(
            self.create_task("reverse", "Lumi")
        )

        self.assertEqual(result, "imuL")

    def test_raises_error_when_text_is_missing(self) -> None:
        task = Task(
            identifier="task-1",
            objective="Transformar texto",
            context={"operation": "uppercase"},
        )

        with self.assertRaisesRegex(
            ValueError,
            "task context must contain 'text'",
        ):
            self.executable.execute(task)


if __name__ == "__main__":
    unittest.main()
