"""
Audio Copilot 

Testes do
LoopAnalyzer.
"""

from routing.analyzers.loop_analyzer import (
    LoopAnalyzer,
)

from routing.route_connection import (
    RouteConnection,
)

from routing.route_diagnostic_report import (
    RouteDiagnosticReport,
)

from routing.route_node import (
    RouteNode,
)

from routing.route_type import (
    RouteType,
)

from routing.routing_graph import (
    RoutingGraph,
)


def create_loop_graph() -> RoutingGraph:
    """
    Cria um grafo
    contendo um loop.
    """

    graph = RoutingGraph()

    node_a = RouteNode(
        name="Canal 1",
        route_type=RouteType.CHANNEL,
    )

    graph.add_connection(
        RouteConnection(
            source=node_a,
            destination=node_a,
        )
    )

    return graph


def create_valid_graph() -> RoutingGraph:
    """
    Cria um grafo
    válido.
    """

    graph = RoutingGraph()

    source = RouteNode(
        name="Canal 1",
        route_type=RouteType.CHANNEL,
    )

    destination = RouteNode(
        name="Main LR",
        route_type=RouteType.MAIN_LR,
    )

    graph.add_connection(
        RouteConnection(
            source=source,
            destination=destination,
        )
    )

    return graph


def test_valid_route() -> None:
    """
    Não deve gerar
    problemas para
    conexões válidas.
    """

    analyzer = LoopAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_valid_graph(),
        report,
    )

    assert report.count() == 0


def test_detect_loop() -> None:
    """
    Deve detectar
    um loop.
    """

    analyzer = LoopAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_loop_graph(),
        report,
    )

    assert report.count() == 1


def test_empty_graph() -> None:
    """
    Grafo vazio não
    deve gerar erros.
    """

    analyzer = LoopAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        RoutingGraph(),
        report,
    )

    assert report.is_empty()


def test_report_type() -> None:
    """
    O relatório deve
    permanecer válido.
    """

    analyzer = LoopAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_valid_graph(),
        report,
    )

    assert isinstance(
        report,
        RouteDiagnosticReport,
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    analyzer = LoopAnalyzer()

    assert isinstance(
        analyzer,
        LoopAnalyzer,
    )



