import unittest
from typing import Sequence

from lumi_core.agents.i_agent import IAgent
from lumi_core.executables.echo_executable import EchoExecutable
from lumi_core.executables.i_executable import IExecutable
from lumi_core.router.static_router import StaticRouter
from lumi_core.tasks.i_task import ITask
from lumi_core.tasks.task import Task


class FakeAgentRegistry:
    def __init__(self, candidates: Sequence[IAgent]) -> None:
        self.candidates = candidates
        self.received_tasks: list[ITask] = []

    def get_candidates(self, task: ITask) -> Sequence[IAgent]:
        self.received_tasks.append(task)
        return self.candidates


class FakeAgent:
    def __init__(self, name: str) -> None:
        self.name = name

    def can_execute(self, task: ITask) -> bool:
        raise AssertionError("Router must not evaluate agent capability")

    def execute(self, task: ITask) -> str:
        return self.name


class StaticRouterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.task = Task("task-1", "Selecionar agente")

    def test_requests_candidates_for_received_task(self) -> None:
        registry = FakeAgentRegistry([])
        router = StaticRouter(registry)

        router.route(self.task)

        self.assertEqual(registry.received_tasks, [self.task])

    def test_selects_first_candidate(self) -> None:
        first = FakeAgent("first")
        second = FakeAgent("second")
        registry = FakeAgentRegistry([first, second])
        router = StaticRouter(registry)

        selected: IExecutable = router.route(self.task)

        self.assertIs(selected, first)

    def test_returns_echo_executable_without_candidates(self) -> None:
        registry = FakeAgentRegistry([])
        router = StaticRouter(registry)

        selected = router.route(self.task)

        self.assertIsInstance(selected, EchoExecutable)


if __name__ == "__main__":
    unittest.main()
