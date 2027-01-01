"""
Audio Copilot 

Testes do
GraphQuery.
"""

from routing.graph_query import (
    GraphQuery,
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
    padrão para os
    testes.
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

    graph.add_connection(
        RouteConnection(
            source=RouteNode(
                name="Canal 2",
                route_type=(
                    RouteType.AUX
                ),
            ),
            destination=RouteNode(
                name="Aux 1",
                route_type=(
                    RouteType.AUX
                ),
            ),
        )
    )

    return graph


def test_get_connections() -> None:
    """
    Deve retornar todas
    as conexões.
    """

    query = (
        GraphQuery(
            create_graph(),
        )
    )

    connections = (
        query.get_connections()
    )

    assert (
        len(
            connections,
        )
        == 2
    )


def test_count_connections() -> None:
    """
    Deve retornar a
    quantidade de
    conexões.
    """

    query = (
        GraphQuery(
            create_graph(),
        )
    )

    assert (
        query.count_connections()
        == 2
    )


def test_is_empty() -> None:
    """
    Deve informar quando
    o grafo estiver vazio.
    """

    query = (
        GraphQuery(
            RoutingGraph(),
        )
    )

    assert (
        query.is_empty()
        is True
    )


def test_find_by_source() -> None:
    """
    Deve localizar
    conexões pela
    origem.
    """

    query = (
        GraphQuery(
            create_graph(),
        )
    )

    connections = (
        query.find_by_source(
            "Canal 1",
        )
    )

    assert (
        len(
            connections,
        )
        == 1
    )

    assert (
        connections[0]
        .source.name
        == "Canal 1"
    )


def test_find_by_destination() -> None:
    """
    Deve localizar
    conexões pelo
    destino.
    """

    query = (
        GraphQuery(
            create_graph(),
        )
    )

    connections = (
        query.find_by_destination(
            "Main LR",
        )
    )

    assert (
        len(
            connections,
        )
        == 1
    )

    assert (
        connections[0]
        .destination.name
        == "Main LR"
    )


def test_get_sources() -> None:
    """
    Deve retornar todos
    os nós de origem.
    """

    query = (
        GraphQuery(
            create_graph(),
        )
    )

    sources = (
        query.get_sources()
    )

    assert (
        len(
            sources,
        )
        == 2
    )

    assert (
        sources[0].name
        == "Canal 1"
    )


def test_get_destinations() -> None:
    """
    Deve retornar todos
    os nós de destino.
    """

    query = (
        GraphQuery(
            create_graph(),
        )
    )

    destinations = (
        query.get_destinations()
    )

    assert (
        len(
            destinations,
        )
        == 2
    )

    assert (
        destinations[0].name
        == "Main LR"
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    query = (
        GraphQuery(
            RoutingGraph(),
        )
    )

    assert isinstance(
        query,
        GraphQuery,
    )


