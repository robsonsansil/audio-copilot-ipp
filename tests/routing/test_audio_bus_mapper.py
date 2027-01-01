"""
Testes do AudioBusMapper.
"""

from routing.audio_bus_mapper import (
    AudioBusMapper,
)
from routing.audio_bus_repository import (
    AudioBusRepository,
)


def test_map_empty_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando o Snapshot
    estiver vazio.
    """

    mapper = (
        AudioBusMapper()
    )

    repository = (
        mapper.map(
            {},
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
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
        AudioBusMapper()
    )

    repository = (
        mapper.map(
            None,
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_map_returns_repository() -> None:
    """
    Deve sempre retornar
    um AudioBusRepository.
    """

    mapper = (
        AudioBusMapper()
    )

    repository = (
        mapper.map(
            {
                "buses": [],
            },
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
    )


def test_map_empty_bus_list() -> None:
    """
    Deve aceitar uma lista
    vazia de barramentos.
    """

    mapper = (
        AudioBusMapper()
    )

    repository = (
        mapper.map(
            {
                "buses": [],
            },
        )
    )

    assert (
        repository.is_empty()
        is True
    )


def test_map_is_idempotent() -> None:
    """
    Deve produzir o mesmo
    resultado para a mesma
    entrada.
    """

    mapper = (
        AudioBusMapper()
    )

    snapshot = {
        "buses": [],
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
        AudioBusMapper()
    )

    assert (
        mapper
        is not None
    )


def test_map_without_buses_key() -> None:
    """
    Deve aceitar um
    Snapshot sem a chave
    'buses'.
    """

    mapper = (
        AudioBusMapper()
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


