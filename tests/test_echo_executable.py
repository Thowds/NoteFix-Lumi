import unittest

from lumi_core.executables.echo_executable import EchoExecutable
from lumi_core.tasks.task import Task


class EchoExecutableTests(unittest.TestCase):
    def setUp(self) -> None:
        self.executable = EchoExecutable()
        self.task = Task("task-1", "Demonstrar a Lumi Core")

    def test_accepts_any_valid_task(self) -> None:
        self.assertTrue(self.executable.can_execute(self.task))

    def test_returns_identifier_and_objective(self) -> None:
        result = self.executable.execute(self.task)

        self.assertIn(self.task.identifier, result)
        self.assertIn(self.task.objective, result)


if __name__ == "__main__":
    unittest.main()
