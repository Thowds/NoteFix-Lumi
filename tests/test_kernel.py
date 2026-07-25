import unittest
from typing import Any

from lumi_core.executables.i_executable import IExecutable
from lumi_core.kernel.kernel import Kernel
from lumi_core.planning.plan import Plan
from lumi_core.tasks.i_task import ITask
from lumi_core.tasks.task import Task


class FakeExecutable:
    def __init__(self, execution_log: list[str]) -> None:
        self.execution_log = execution_log

    def can_execute(self, task: ITask) -> bool:
        return True

    def execute(self, task: ITask) -> str:
        self.execution_log.append(task.identifier)
        return f"resultado-{task.identifier}"


class FakeRouter:
    def __init__(self) -> None:
        self.routed_tasks: list[ITask] = []
        self.execution_log: list[str] = []
        self.executables: list[IExecutable] = []

    def route(self, task: ITask) -> IExecutable:
        executable = FakeExecutable(self.execution_log)
        self.routed_tasks.append(task)
        self.executables.append(executable)
        return executable


class KernelTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tasks = [
            Task("task-1", "Primeira tarefa"),
            Task("task-2", "Segunda tarefa"),
            Task("task-3", "Terceira tarefa"),
        ]
        self.plan = Plan("Executar fluxo mínimo", self.tasks)
        self.router = FakeRouter()
        self.kernel = Kernel(self.router)

    def test_preserves_task_order_when_routing(self) -> None:
        self.kernel.execute(self.plan)

        routed_identifiers = [
            task.identifier for task in self.router.routed_tasks
        ]
        self.assertEqual(
            routed_identifiers,
            ["task-1", "task-2", "task-3"],
        )

    def test_routes_each_task_individually(self) -> None:
        self.kernel.execute(self.plan)

        self.assertEqual(len(self.router.routed_tasks), len(self.tasks))
        for expected, routed in zip(
            self.tasks,
            self.router.routed_tasks,
            strict=True,
        ):
            self.assertIs(routed, expected)

    def test_executes_all_tasks(self) -> None:
        self.kernel.execute(self.plan)

        self.assertEqual(
            self.router.execution_log,
            ["task-1", "task-2", "task-3"],
        )
        self.assertEqual(len(self.router.executables), len(self.tasks))

    def test_returns_results_in_task_order(self) -> None:
        results: list[Any] = self.kernel.execute(self.plan)

        self.assertEqual(
            results,
            ["resultado-task-1", "resultado-task-2", "resultado-task-3"],
        )


if __name__ == "__main__":
    unittest.main()
