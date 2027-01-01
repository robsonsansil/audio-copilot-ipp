"""
Audio Copilot 

Testes do
RouteDiagnosticEngine.
"""

from routing.route_connection import (
    RouteConnection,
)

from routing.route_diagnostic_engine import (
    RouteDiagnosticEngine,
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


def create_graph() -> RoutingGraph:
    """
    Cria um grafo
    válido para
    testes.
    """

    graph = RoutingGraph()

    channel = RouteNode(
        name="Canal 1",
        route_type=RouteType.CHANNEL,
    )

    main = RouteNode(
        name="Main LR",
        route_type=RouteType.MAIN_LR,
    )

    graph.add_connection(
        RouteConnection(
            source=channel,
            destination=main,
        )
    )

    return graph


def create_empty_graph() -> RoutingGraph:
    """
    Cria um grafo
    vazio.
    """

    return RoutingGraph()


def test_analyze_empty_graph() -> None:
    """
    Deve aceitar um
    grafo vazio.
    """

    engine = (
        RouteDiagnosticEngine()
    )

    report = (
        engine.analyze(
            create_empty_graph(),
        )
    )

    assert isinstance(
        report,
        RouteDiagnosticReport,
    )


def test_analyze_returns_report() -> None:
    """
    Deve retornar um
    RouteDiagnosticReport.
    """

    engine = (
        RouteDiagnosticEngine()
    )

    report = (
        engine.analyze(
            create_graph(),
        )
    )

    assert isinstance(
        report,
        RouteDiagnosticReport,
    )


def test_report_is_empty() -> None:
    """
    Não deve gerar
    problemas para um
    roteamento válido.
    """

    engine = (
        RouteDiagnosticEngine()
    )

    report = (
        engine.analyze(
            create_graph(),
        )
    )

    assert report.is_empty()


def test_analyzer_count() -> None:
    """
    Deve possuir
    todos os
    analisadores.
    """

    engine = (
        RouteDiagnosticEngine()
    )

    assert (
        engine.analyzer_count()
        == 5
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    engine = (
        RouteDiagnosticEngine()
    )

    assert isinstance(
        engine,
        RouteDiagnosticEngine,
    )


