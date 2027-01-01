"""
Audio Copilot 

Testes do
RouteDetector.
"""

from routing.route_detector import (
    RouteDetector,
)

from routing.route_repository import (
    RouteRepository,
)


def test_detect_empty_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando o Snapshot
    estiver vazio.
    """

    detector = (
        RouteDetector()
    )

    repository = (
        detector.detect(
            {},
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


def test_detect_none_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando receber None.
    """

    detector = (
        RouteDetector()
    )

    repository = (
        detector.detect(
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


def test_detect_returns_repository() -> None:
    """
    Deve sempre retornar
    um RouteRepository.
    """

    detector = (
        RouteDetector()
    )

    repository = (
        detector.detect(
            {
                "routes": [],
            },
        )
    )

    assert isinstance(
        repository,
        RouteRepository,
    )


def test_detect_empty_route_list() -> None:
    """
    Deve aceitar uma
    lista vazia de
    rotas.
    """

    detector = (
        RouteDetector()
    )

    repository = (
        detector.detect(
            {
                "routes": [],
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_one_route() -> None:
    """
    Deve detectar
    uma rota.
    """

    detector = (
        RouteDetector()
    )

    repository = (
        detector.detect(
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
        route.source.name
        == "Canal 1"
    )

    assert (
        route.destination.name
        == "Main LR"
    )


def test_detect_without_routes_key() -> None:
    """
    Deve aceitar um
    Snapshot sem a
    chave routes.
    """

    detector = (
        RouteDetector()
    )

    repository = (
        detector.detect(
            {
                "console": "Ui24R",
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_is_idempotent() -> None:
    """
    Deve produzir o
    mesmo resultado
    para a mesma
    entrada.
    """

    detector = (
        RouteDetector()
    )

    snapshot = {
        "routes": [],
    }

    first = (
        detector.detect(
            snapshot,
        )
    )

    second = (
        detector.detect(
            snapshot,
        )
    )

    assert (
        first.count()
        == second.count()
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    detector = (
        RouteDetector()
    )

    assert isinstance(
        detector,
        RouteDetector,
    )


