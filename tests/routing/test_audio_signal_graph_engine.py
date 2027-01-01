"""
Audio Copilot 

Testes do
AudioSignalGraphEngine.
"""

from routing.audio_signal_graph_engine import (
    AudioSignalGraphEngine,
)

from routing.route import (
    Route,
)

from routing.route_node import (
    RouteNode,
)

from routing.route_repository import (
    RouteRepository,
)

from routing.route_type import (
    RouteType,
)

from routing.routing_graph import (
    RoutingGraph,
)


def create_repository() -> RouteRepository:
    """
    Cria um repositório
    contendo uma rota.
    """

    route = Route()

    route.add_node(
        RouteNode(
            name="Canal 1",
            route_type=(
                RouteType.AUX
            ),
        )
    )

    route.add_node(
        RouteNode(
            name="Main LR",
            route_type=(
                RouteType.MAIN_LR
            ),
        )
    )

    repository = (
        RouteRepository()
    )

    repository.add(
        route,
    )

    return repository


def test_build_empty_repository() -> None:
    """
    Deve construir um
    grafo vazio quando
    o repositório não
    possuir rotas.
    """

    engine = (
        AudioSignalGraphEngine()
    )

    repository = (
        RouteRepository()
    )

    graph = (
        engine.build(
            repository,
        )
    )

    assert isinstance(
        graph,
        RoutingGraph,
    )

    assert (
        graph.count()
        == 0
    )


def test_build_one_route() -> None:
    """
    Deve construir um
    grafo contendo uma
    conexão.
    """

    engine = (
        AudioSignalGraphEngine()
    )

    graph = (
        engine.build(
            create_repository(),
        )
    )

    assert (
        graph.count()
        == 1
    )


def test_build_returns_graph() -> None:
    """
    Deve retornar um
    RoutingGraph.
    """

    engine = (
        AudioSignalGraphEngine()
    )

    graph = (
        engine.build(
            create_repository(),
        )
    )

    assert isinstance(
        graph,
        RoutingGraph,
    )


def test_build_connection() -> None:
    """
    Deve criar uma
    conexão entre
    origem e destino.
    """

    engine = (
        AudioSignalGraphEngine()
    )

    graph = (
        engine.build(
            create_repository(),
        )
    )

    connection = (
        graph.get_connections()[0]
    )

    assert (
        connection.source.name
        == "Canal 1"
    )

    assert (
        connection.destination.name
        == "Main LR"
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    engine = (
        AudioSignalGraphEngine()
    )

    assert isinstance(
        engine,
        AudioSignalGraphEngine,
    )


