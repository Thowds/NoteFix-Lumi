import unittest

from lumi_core.kernel.kernel import Kernel
from lumi_core.planning.simple_planner import SimplePlanner
from lumi_core.request.request import Request
from lumi_core.router.static_router import StaticRouter


class DemoFlowTests(unittest.TestCase):
    def test_executes_complete_local_flow(self) -> None:
        objective = "Executar demonstração local"
        request = Request(
            objective=objective,
            context={},
            metadata={},
        )

        plan = SimplePlanner().create_plan(request)
        results = Kernel(StaticRouter()).execute(plan)

        self.assertEqual(len(results), 1)
        self.assertIn("task-1", results[0])
        self.assertIn(objective, results[0])


if __name__ == "__main__":
    unittest.main()
