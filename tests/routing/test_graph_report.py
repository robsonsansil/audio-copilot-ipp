"""
Audio Copilot 

Testes do
GraphReport.
"""

from routing.graph_report import (
    GraphReport,
)

from routing.route_connection import (
    RouteConnection,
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
    padrão.
    """

    graph = (
        RoutingGraph()
    )

    graph.add_connection(
        RouteConnection(
            source=RouteNode(
                name="Canal 1",
                route_type=(
                    RouteType.AUX
                ),
            ),
            destination=RouteNode(
                name="Main LR",
                route_type=(
                    RouteType.MAIN_LR
                ),
            ),
        )
    )

    return graph


def test_total_connections() -> None:
    """
    Deve retornar a
    quantidade de
    conexões.
    """

    report = (
        GraphReport(
            create_graph(),
        )
    )

    assert (
        report.total_connections()
        == 1
    )


def test_is_empty_false() -> None:
    """
    Deve informar
    que o grafo
    não está vazio.
    """

    report = (
        GraphReport(
            create_graph(),
        )
    )

    assert (
        report.is_empty()
        is False
    )


def test_is_empty_true() -> None:
    """
    Deve informar
    quando o grafo
    estiver vazio.
    """

    report = (
        GraphReport(
            RoutingGraph(),
        )
    )

    assert (
        report.is_empty()
        is True
    )


def test_summary() -> None:
    """
    Deve gerar um
    resumo.
    """

    report = (
        GraphReport(
            create_graph(),
        )
    )

    summary = (
        report.summary()
    )

    assert (
        summary[
            "connections"
        ]
        == 1
    )

    assert (
        summary[
            "empty"
        ]
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    report = (
        GraphReport(
            RoutingGraph(),
        )
    )

    assert isinstance(
        report,
        GraphReport,
    )


