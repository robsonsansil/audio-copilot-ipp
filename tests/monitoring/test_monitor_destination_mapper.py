"""
Testes do
MonitorDestinationMapper.
"""

from monitoring.monitor_destination import (
    MonitorDestination,
)
from monitoring.monitor_destination_mapper import (
    MonitorDestinationMapper,
)
from monitoring.monitor_destination_repository import (
    MonitorDestinationRepository,
)


def test_map_empty_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando o Snapshot
    estiver vazio.
    """

    mapper = (
        MonitorDestinationMapper()
    )

    repository = (
        mapper.map(
            {},
        )
    )

    assert isinstance(
        repository,
        MonitorDestinationRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_map_none_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando receber None.
    """

    mapper = (
        MonitorDestinationMapper()
    )

    repository = (
        mapper.map(
            None,
        )
    )

    assert isinstance(
        repository,
        MonitorDestinationRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_map_returns_repository() -> None:
    """
    Deve sempre retornar
    um MonitorDestinationRepository.
    """

    mapper = (
        MonitorDestinationMapper()
    )

    repository = (
        mapper.map(
            {
                "destinations": [],
            },
        )
    )

    assert isinstance(
        repository,
        MonitorDestinationRepository,
    )


def test_map_empty_destination_list() -> None:
    """
    Deve aceitar uma lista
    vazia de destinos.
    """

    mapper = (
        MonitorDestinationMapper()
    )

    repository = (
        mapper.map(
            {
                "destinations": [],
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_map_is_idempotent() -> None:
    """
    Deve produzir o mesmo
    resultado para a mesma
    entrada.
    """

    mapper = (
        MonitorDestinationMapper()
    )

    snapshot = {
        "destinations": [],
    }

    first = (
        mapper.map(
            snapshot,
        )
    )

    second = (
        mapper.map(
            snapshot,
        )
    )

    assert (
        first.count()
        == second.count()
    )


def test_mapper_instance() -> None:
    """
    Deve permitir criar
    uma instância do
    mapper.
    """

    mapper = (
        MonitorDestinationMapper()
    )

    assert (
        mapper
        is not None
    )


def test_map_without_destinations_key() -> None:
    """
    Deve aceitar um
    Snapshot sem a chave
    'destinations'.
    """

    mapper = (
        MonitorDestinationMapper()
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


def test_create_monitor_destination() -> None:
    """
    Deve criar um
    MonitorDestination.
    """

    mapper = (
        MonitorDestinationMapper()
    )

    destination = (
        mapper.create(
            name="Monitor Pastor",
        )
    )

    assert isinstance(
        destination,
        MonitorDestination,
    )


