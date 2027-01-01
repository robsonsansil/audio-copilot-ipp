"""
Audio Copilot 

Testes do
OrphanBusAnalyzer.
"""

from routing.analyzers.orphan_bus_analyzer import (
    OrphanBusAnalyzer,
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
    contendo um
    barramento com
    entrada e saída.
    """

    graph = RoutingGraph()

    channel = RouteNode(
        name="Canal 1",
        route_type=RouteType.CHANNEL,
    )

    aux = RouteNode(
        name="Aux 1",
        route_type=RouteType.AUX,
    )

    main = RouteNode(
        name="Main LR",
        route_type=RouteType.MAIN_LR,
    )

    graph.add_connection(
        RouteConnection(
            source=channel,
            destination=aux,
        )
    )

    graph.add_connection(
        RouteConnection(
            source=aux,
            destination=main,
        )
    )

    return graph


def create_orphan_bus_graph() -> RoutingGraph:
    """
    Cria um grafo
    contendo um
    barramento sem
    saída.
    """

    graph = RoutingGraph()

    channel = RouteNode(
        name="Canal 1",
        route_type=RouteType.CHANNEL,
    )

    aux = RouteNode(
        name="Aux 2",
        route_type=RouteType.AUX,
    )

    graph.add_connection(
        RouteConnection(
            source=channel,
            destination=aux,
        )
    )

    return graph


def test_valid_route() -> None:
    """
    Não deve gerar
    problemas para
    barramentos
    corretamente
    conectados.
    """

    analyzer = OrphanBusAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_valid_graph(),
        report,
    )

    assert report.count() == 0


def test_detect_orphan_bus() -> None:
    """
    Deve detectar
    barramento sem
    saída.
    """

    analyzer = OrphanBusAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_orphan_bus_graph(),
        report,
    )

    assert report.count() == 1


def test_empty_graph() -> None:
    """
    Grafo vazio não
    deve gerar
    problemas.
    """

    analyzer = OrphanBusAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        RoutingGraph(),
        report,
    )

    assert report.is_empty()


def test_report_type() -> None:
    """
    Deve retornar um
    relatório válido.
    """

    analyzer = OrphanBusAnalyzer()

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

    analyzer = OrphanBusAnalyzer()

    assert isinstance(
        analyzer,
        OrphanBusAnalyzer,
    )


