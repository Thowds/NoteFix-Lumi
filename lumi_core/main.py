from lumi_core.agents.static_agent_registry import StaticAgentRegistry
from lumi_core.agents.text_agent import TextAgent
from lumi_core.kernel.kernel import Kernel
from lumi_core.planning.simple_planner import SimplePlanner
from lumi_core.request.request import Request
from lumi_core.router.static_router import StaticRouter


def main() -> None:
    objective = input("Informe o objetivo: ")
    if not objective.strip():
        print("Objetivo vazio. Execução encerrada.")
        return

    request = Request(
        objective=objective,
        context={},
        metadata={},
    )
    plan = SimplePlanner().create_plan(request)
    agent_registry = StaticAgentRegistry([TextAgent()])
    results = Kernel(StaticRouter(agent_registry)).execute(plan)

    print("Resultados:")
    for result in results:
        print(result)


if __name__ == "__main__":
    main()
