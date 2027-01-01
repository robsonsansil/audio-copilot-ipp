"""
Audio Copilot 

Testes do
RouteRepository.
"""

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


def create_route() -> Route:
    """
    Cria uma rota
    padrão para os
    testes.
    """

    route = Route(
        enabled=True,
    )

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

    return route


def test_add() -> None:
    """
    Deve adicionar
    uma rota ao
    repositório.
    """

    repository = (
        RouteRepository()
    )

    repository.add(
        create_route(),
    )

    assert (
        repository.count()
        == 1
    )


def test_get_all() -> None:
    """
    Deve retornar
    todas as rotas.
    """

    repository = (
        RouteRepository()
    )

    route = (
        create_route()
    )

    repository.add(
        route,
    )

    routes = (
        repository.get_all()
    )

    assert (
        len(routes)
        == 1
    )

    assert (
        routes[0]
        == route
    )


def test_clear() -> None:
    """
    Deve remover todas
    as rotas.
    """

    repository = (
        RouteRepository()
    )

    repository.add(
        create_route(),
    )

    repository.clear()

    assert (
        repository.count()
        == 0
    )


def test_count() -> None:
    """
    Deve retornar a
    quantidade de
    rotas.
    """

    repository = (
        RouteRepository()
    )

    repository.add(
        create_route(),
    )

    assert (
        repository.count()
        == 1
    )


def test_is_empty() -> None:
    """
    Deve informar
    quando o
    repositório
    estiver vazio.
    """

    repository = (
        RouteRepository()
    )

    assert (
        repository.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar
    quando o
    repositório não
    estiver vazio.
    """

    repository = (
        RouteRepository()
    )

    repository.add(
        create_route(),
    )

    assert (
        repository.is_empty()
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    repository = (
        RouteRepository()
    )

    assert isinstance(
        repository,
        RouteRepository,
    )


