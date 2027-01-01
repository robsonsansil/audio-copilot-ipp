"""
Audio Copilot 

Testes do
FlowAnalyzer.
"""

from routing.analyzers.flow_analyzer import (
    FlowAnalyzer,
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


def create_incomplete_graph() -> RoutingGraph:
    """
    Cria um grafo
    contendo uma
    conexão sem
    destino.
    """

    graph = RoutingGraph()

    source = RouteNode(
        name="Canal 1",
        route_type=RouteType.CHANNEL,
    )

    graph.add_connection(
        RouteConnection(
            source=source,
            destination=None,
        )
    )

    return graph


def test_valid_route() -> None:
    """
    Não deve gerar
    problemas para
    conexões válidas.
    """

    analyzer = FlowAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_valid_graph(),
        report,
    )

    assert report.count() == 0


def test_empty_graph() -> None:
    """
    Grafo vazio não
    deve gerar
    problemas.
    """

    analyzer = FlowAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        RoutingGraph(),
        report,
    )

    assert report.is_empty()


def test_incomplete_route() -> None:
    """
    Deve detectar uma
    conexão com fluxo
    incompleto.
    """

    analyzer = FlowAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_incomplete_graph(),
        report,
    )

    assert report.count() == 1


def test_report_type() -> None:
    """
    Deve manter o
    tipo correto do
    relatório.
    """

    analyzer = FlowAnalyzer()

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

    analyzer = FlowAnalyzer()

    assert isinstance(
        analyzer,
        FlowAnalyzer,
    )



