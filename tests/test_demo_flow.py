import unittest

from lumi_core.agents.static_agent_registry import StaticAgentRegistry
from lumi_core.agents.text_agent import TextAgent
from lumi_core.kernel.kernel import Kernel
from lumi_core.planning.simple_planner import SimplePlanner
from lumi_core.request.request import Request
from lumi_core.router.static_router import StaticRouter


class DemoFlowTests(unittest.TestCase):
    def execute_request(self, request: Request) -> list[object]:
        plan = SimplePlanner().create_plan(request)
        registry = StaticAgentRegistry([TextAgent()])
        return Kernel(StaticRouter(registry)).execute(plan)

    def test_executes_complete_local_flow(self) -> None:
        objective = "Executar demonstração local"
        request = Request(
            objective=objective,
            context={},
            metadata={},
        )

        results = self.execute_request(request)

        self.assertEqual(len(results), 1)
        self.assertIn("task-1", results[0])
        self.assertIn(objective, results[0])

    def test_executes_complete_text_agent_flow(self) -> None:
        request = Request(
            objective="Converter texto",
            context={
                "operation": "uppercase",
                "text": "Lumi Core",
            },
            metadata={},
        )

        results = self.execute_request(request)

        self.assertEqual(results, ["LUMI CORE"])


if __name__ == "__main__":
    unittest.main()
