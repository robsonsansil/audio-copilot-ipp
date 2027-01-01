"""
Audio Copilot 

Testes do
RoutingGraph.
"""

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


def create_connection() -> RouteConnection:
    """
    Cria uma conexão
    padrão para os
    testes.
    """

    return RouteConnection(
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


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    graph = (
        RoutingGraph()
    )

    assert isinstance(
        graph,
        RoutingGraph,
    )


def test_add_connection() -> None:
    """
    Deve adicionar uma
    conexão ao grafo.
    """

    graph = (
        RoutingGraph()
    )

    graph.add_connection(
        create_connection(),
    )

    assert (
        graph.count()
        == 1
    )


def test_get_connections() -> None:
    """
    Deve retornar todas
    as conexões.
    """

    graph = (
        RoutingGraph()
    )

    connection = (
        create_connection()
    )

    graph.add_connection(
        connection,
    )

    connections = (
        graph.get_connections()
    )

    assert (
        len(
            connections,
        )
        == 1
    )

    assert (
        connections[0]
        == connection
    )


def test_count() -> None:
    """
    Deve retornar a
    quantidade de
    conexões.
    """

    graph = (
        RoutingGraph()
    )

    graph.add_connection(
        create_connection(),
    )

    assert (
        graph.count()
        == 1
    )


def test_clear() -> None:
    """
    Deve remover todas
    as conexões.
    """

    graph = (
        RoutingGraph()
    )

    graph.add_connection(
        create_connection(),
    )

    graph.clear()

    assert (
        graph.count()
        == 0
    )


def test_is_empty() -> None:
    """
    Deve informar
    quando o grafo
    estiver vazio.
    """

    graph = (
        RoutingGraph()
    )

    assert (
        graph.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar
    quando o grafo
    não estiver vazio.
    """

    graph = (
        RoutingGraph()
    )

    graph.add_connection(
        create_connection(),
    )

    assert (
        graph.is_empty()
        is False
    )


