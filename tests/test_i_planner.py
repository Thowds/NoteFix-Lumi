import unittest
from typing import Any, Mapping

from lumi_core.planning.i_planner import IPlanner
from lumi_core.planning.plan import Plan
from lumi_core.tasks.task import Task


class FakePlanner:
    def create_plan(self, request: Mapping[str, Any]) -> Plan:
        objective = str(request["objective"])
        return Plan(
            objective=objective,
            tasks=[Task("task-1", objective, request)],
        )


class IPlannerTests(unittest.TestCase):
    def test_compatible_implementation_produces_plan(self) -> None:
        planner: IPlanner = FakePlanner()

        plan = planner.create_plan(
            {
                "objective": "Validar contrato de planejamento",
                "context": {"source": "test"},
            }
        )

        self.assertIsInstance(plan, Plan)
        self.assertEqual(plan.objective, "Validar contrato de planejamento")
        self.assertEqual(
            [task.identifier for task in plan.tasks],
            ["task-1"],
        )


if __name__ == "__main__":
    unittest.main()
