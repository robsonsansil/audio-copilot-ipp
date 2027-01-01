"""
Audio Copilot 

Testes do
DestinationAnalyzer.
"""

from routing.analyzers.destination_analyzer import (
    DestinationAnalyzer,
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


def create_connection(
    with_destination: bool = True,
) -> RouteConnection:
    """
    Cria uma conexão
    para testes.
    """

    source = RouteNode(
        name="Canal 1",
        route_type=RouteType.CHANNEL,
    )

    destination = None

    if with_destination:
        destination = RouteNode(
            name="Main LR",
            route_type=RouteType.MAIN_LR,
        )

    return RouteConnection(
        source=source,
        destination=destination,
    )


def create_graph() -> RoutingGraph:
    """
    Grafo válido.
    """

    graph = RoutingGraph()

    graph.add_connection(
        create_connection()
    )

    return graph


def create_graph_without_destination() -> RoutingGraph:
    """
    Grafo contendo
    conexão sem destino.
    """

    graph = RoutingGraph()

    graph.add_connection(
        create_connection(
            False,
        )
    )

    return graph


def test_valid_route() -> None:
    """
    Não deve gerar
    problemas quando
    todas as conexões
    possuem destino.
    """

    analyzer = DestinationAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_graph(),
        report,
    )

    assert report.count() == 0


def test_route_without_destination() -> None:
    """
    Deve detectar
    conexão sem
    destino.
    """

    analyzer = DestinationAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_graph_without_destination(),
        report,
    )

    assert report.count() == 1


def test_empty_graph() -> None:
    """
    Grafo vazio não
    deve gerar erros.
    """

    analyzer = DestinationAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        RoutingGraph(),
        report,
    )

    assert report.is_empty()


def test_report_type() -> None:
    """
    Deve manter o
    tipo correto do
    relatório.
    """

    analyzer = DestinationAnalyzer()

    report = RouteDiagnosticReport()

    analyzer.analyze(
        create_graph(),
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

    analyzer = DestinationAnalyzer()

    assert isinstance(
        analyzer,
        DestinationAnalyzer,
    )



