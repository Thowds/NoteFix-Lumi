import unittest
from typing import Any

from lumi_core.agents.i_agent_registry import IAgentRegistry
from lumi_core.agents.static_agent_registry import StaticAgentRegistry
from lumi_core.tasks.i_task import ITask
from lumi_core.tasks.task import Task


class FakeAgent:
    def __init__(self, name: str, compatible: bool) -> None:
        self.name = name
        self.compatible = compatible
        self.executed = False

    def can_execute(self, task: ITask) -> bool:
        return self.compatible

    def execute(self, task: ITask) -> Any:
        self.executed = True
        return None


class StaticAgentRegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.task = Task("task-1", "Consultar agentes")

    def test_empty_registry_returns_no_candidates(self) -> None:
        registry: IAgentRegistry = StaticAgentRegistry([])

        self.assertEqual(registry.get_candidates(self.task), ())

    def test_returns_one_compatible_agent(self) -> None:
        agent = FakeAgent("agent-1", compatible=True)
        registry = StaticAgentRegistry([agent])

        self.assertEqual(
            registry.get_candidates(self.task),
            (agent,),
        )

    def test_returns_multiple_compatible_agents(self) -> None:
        first = FakeAgent("agent-1", compatible=True)
        second = FakeAgent("agent-2", compatible=True)
        registry = StaticAgentRegistry([first, second])

        self.assertEqual(
            registry.get_candidates(self.task),
            (first, second),
        )

    def test_preserves_original_agent_order(self) -> None:
        first = FakeAgent("first", compatible=True)
        second = FakeAgent("second", compatible=True)
        third = FakeAgent("third", compatible=True)
        registry = StaticAgentRegistry([third, first, second])

        candidates = registry.get_candidates(self.task)

        self.assertEqual(
            [agent.name for agent in candidates],
            ["third", "first", "second"],
        )

    def test_excludes_incompatible_agents(self) -> None:
        compatible = FakeAgent("compatible", compatible=True)
        incompatible = FakeAgent("incompatible", compatible=False)
        registry = StaticAgentRegistry(
            [incompatible, compatible]
        )

        self.assertEqual(
            registry.get_candidates(self.task),
            (compatible,),
        )

    def test_is_immutable_in_relation_to_original_list(self) -> None:
        original = FakeAgent("original", compatible=True)
        added_later = FakeAgent("added-later", compatible=True)
        agents = [original]
        registry = StaticAgentRegistry(agents)

        agents.clear()
        agents.append(added_later)

        self.assertEqual(
            registry.get_candidates(self.task),
            (original,),
        )

    def test_does_not_execute_candidates(self) -> None:
        agent = FakeAgent("agent-1", compatible=True)
        registry = StaticAgentRegistry([agent])

        registry.get_candidates(self.task)

        self.assertFalse(agent.executed)


if __name__ == "__main__":
    unittest.main()
