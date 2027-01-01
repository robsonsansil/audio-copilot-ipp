"""
Audio Copilot 

Testes da
Route.
"""

from routing.route import (
    Route,
)

from routing.route_node import (
    RouteNode,
)

from routing.route_type import (
    RouteType,
)


def create_route() -> Route:
    """
    Cria uma rota
    padrão para os
    testes.
    """

    return Route(
    nodes=[
        RouteNode(
            name="Canal 1",
            route_type=(
                RouteType.AUX
            ),
        ),
        RouteNode(
            name="Main LR",
            route_type=(
                RouteType.MAIN_LR
            ),
        ),
    ],
    enabled=True,
)


def test_source() -> None:
    """
    Deve armazenar
    corretamente a
    origem.
    """

    route = (
        create_route()
    )

    assert (
        route.source.name
        == "Canal 1"
    )


def test_destination() -> None:
    """
    Deve armazenar
    corretamente o
    destino.
    """

    route = (
        create_route()
    )

    assert (
        route.destination.name
        == "Main LR"
    )


def test_enabled() -> None:
    """
    Deve armazenar
    corretamente o
    estado habilitado.
    """

    route = (
        create_route()
    )

    assert (
        route.enabled
        is True
    )


def test_is_enabled() -> None:
    """
    Deve informar quando
    a rota está
    habilitada.
    """

    route = (
        create_route()
    )

    assert (
        route.is_enabled()
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    route = (
        create_route()
    )

    assert isinstance(
        route,
        Route,
    )



