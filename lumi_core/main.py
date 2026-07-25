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
    results = Kernel(StaticRouter()).execute(plan)

    print("Resultados:")
    for result in results:
        print(result)


if __name__ == "__main__":
    main()
