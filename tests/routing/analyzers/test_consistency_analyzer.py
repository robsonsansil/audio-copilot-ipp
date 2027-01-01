"""
Audio Copilot 

Testes do
ConsistencyAnalyzer.
"""

from routing.analyzers.consistency_analyzer import (
    ConsistencyAnalyzer,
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
    totalmente válido.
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
            enabled=True,
        )
    )

    return graph


def create_disabled_connection_graph() -> RoutingGraph:
    """
    Cria um grafo com
    uma conexão
    desabilitada.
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
            enabled=False,
        )
    )

    return graph


def test_valid_route() -> None:
    """
    Não deve gerar
    inconsistências para
    conexões válidas.
    """

    analyzer = (
        ConsistencyAnalyzer()
    )

    report = (
        RouteDiagnosticReport()
    )

    analyzer.analyze(
        create_valid_graph(),
        report,
    )

    assert (
        report.count()
        == 0
    )


def test_disabled_route() -> None:
    """
    Deve detectar uma
    conexão desabilitada.
    """

    analyzer = (
        ConsistencyAnalyzer()
    )

    report = (
        RouteDiagnosticReport()
    )

    analyzer.analyze(
        create_disabled_connection_graph(),
        report,
    )

    assert (
        report.count()
        == 1
    )


def test_empty_graph() -> None:
    """
    Grafo vazio não
    deve gerar erros.
    """

    analyzer = (
        ConsistencyAnalyzer()
    )

    report = (
        RouteDiagnosticReport()
    )

    analyzer.analyze(
        RoutingGraph(),
        report,
    )

    assert (
        report.is_empty()
    )


def test_report_type() -> None:
    """
    O relatório deve
    permanecer válido.
    """

    analyzer = (
        ConsistencyAnalyzer()
    )

    report = (
        RouteDiagnosticReport()
    )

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

    analyzer = (
        ConsistencyAnalyzer()
    )

    assert isinstance(
        analyzer,
        ConsistencyAnalyzer,
    )



