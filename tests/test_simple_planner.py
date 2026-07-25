import unittest

from lumi_core.planning.plan import Plan
from lumi_core.planning.simple_planner import SimplePlanner
from lumi_core.request.request import Request


class SimplePlannerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.planner = SimplePlanner()
        self.request = Request(
            objective="Executar planejamento simples",
            context={
                "user": "Lumi",
                "constraints": ["local", "determinístico"],
            },
            metadata={"source": "test"},
        )

    def test_creates_plan(self) -> None:
        plan = self.planner.create_plan(self.request)

        self.assertIsInstance(plan, Plan)

    def test_creates_exactly_one_task_with_predictable_identifier(self) -> None:
        plan = self.planner.create_plan(self.request)

        self.assertEqual(len(plan.tasks), 1)
        self.assertEqual(plan.tasks[0].identifier, "task-1")

    def test_preserves_objective(self) -> None:
        plan = self.planner.create_plan(self.request)

        self.assertEqual(plan.objective, self.request.objective)
        self.assertEqual(plan.tasks[0].objective, self.request.objective)

    def test_preserves_request_context_as_task_context(self) -> None:
        plan = self.planner.create_plan(self.request)

        self.assertEqual(
            dict(plan.tasks[0].context),
            {
                "user": "Lumi",
                "constraints": ["local", "determinístico"],
            },
        )

    def test_raises_error_when_objective_is_empty(self) -> None:
        for objective in ("", "   "):
            with self.subTest(objective=objective):
                with self.assertRaises(ValueError):
                    self.planner.create_plan(
                        Request(
                            objective=objective,
                            context={},
                            metadata={},
                        )
                    )


if __name__ == "__main__":
    unittest.main()
