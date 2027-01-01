"""
Audio Copilot 

Testes do
RouteMapper.
"""

from routing.route import (
    Route,
)

from routing.route_mapper import (
    RouteMapper,
)

from routing.route_repository import (
    RouteRepository,
)


def test_map_none() -> None:
    """
    Deve aceitar um
    Snapshot nulo.
    """

    mapper = (
        RouteMapper()
    )

    repository = (
        mapper.map(
            None,
        )
    )

    assert isinstance(
        repository,
        RouteRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_map_empty_snapshot() -> None:
    """
    Deve aceitar um
    Snapshot vazio.
    """

    mapper = (
        RouteMapper()
    )

    repository = (
        mapper.map(
            {},
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_map_empty_route_list() -> None:
    """
    Deve aceitar uma
    lista vazia de
    rotas.
    """

    mapper = (
        RouteMapper()
    )

    repository = (
        mapper.map(
            {
                "routes": [],
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_map_without_routes_key() -> None:
    """
    Deve aceitar um
    Snapshot sem a
    chave routes.
    """

    mapper = (
        RouteMapper()
    )

    repository = (
        mapper.map(
            {
                "console": "Ui24R",
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_map_one_route() -> None:
    """
    Deve mapear uma
    única rota.
    """

    mapper = (
        RouteMapper()
    )

    repository = (
        mapper.map(
            {
                "routes": [
                    {
                        "source": "Canal 1",
                        "destination": (
                            "Main LR"
                        ),
                        "enabled": True,
                    },
                ],
            },
        )
    )

    assert (
        repository.count()
        == 1
    )

    route = (
        repository.get_all()[0]
    )

    assert (
        route.enabled
        is True
    )

    assert (
        route.count()
        == 2
    )


def test_create_route() -> None:
    """
    Deve criar uma
    Route.
    """

    mapper = (
        RouteMapper()
    )

    route = (
        mapper.create(
            {
                "source": "Canal 1",
                "destination": (
                    "Main LR"
                ),
                "enabled": True,
            },
        )
    )

    assert isinstance(
        route,
        Route,
    )

    assert (
        route.count()
        == 2
    )


def test_create_default_enabled() -> None:
    """
    Deve assumir
    enabled=True
    quando omitido.
    """

    mapper = (
        RouteMapper()
    )

    route = (
        mapper.create(
            {
                "source": "Canal 1",
                "destination": (
                    "Main LR"
                ),
            },
        )
    )

    assert (
        route.enabled
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    mapper = (
        RouteMapper()
    )

    assert isinstance(
        mapper,
        RouteMapper,
    )


