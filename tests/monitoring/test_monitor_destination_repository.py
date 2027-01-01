"""
Testes do
MonitorDestinationRepository.
"""

from monitoring.monitor_destination import (
    MonitorDestination,
)
from monitoring.monitor_destination_repository import (
    MonitorDestinationRepository,
)
from monitoring.monitor_destination_type import (
    MonitorDestinationType,
)


def create_destination(
    name: str,
) -> MonitorDestination:
    """
    Cria um destino de
    monitoramento.
    """

    return MonitorDestination(
        name=name,
        destination_type=(
            MonitorDestinationType.PASTOR_MONITOR
        ),
        priority=1,
        recommendation_profile=(
            "default"
        ),
        physical_output="Out 1",
    )


def create_repository(
) -> MonitorDestinationRepository:
    """
    Cria um repositório
    para os testes.
    """

    repository = (
        MonitorDestinationRepository()
    )

    repository.add(
        create_destination(
            "Monitor Pastor",
        ),
    )

    repository.add(
        create_destination(
            "Monitor Vocal",
        ),
    )

    repository.add(
        create_destination(
            "Monitor Banda",
        ),
    )

    return repository


def test_add() -> None:
    """
    Deve adicionar um
    destino.
    """

    repository = (
        MonitorDestinationRepository()
    )

    repository.add(
        create_destination(
            "Monitor Pastor",
        ),
    )

    assert (
        repository.count()
        == 1
    )


def test_count() -> None:
    """
    Deve retornar a
    quantidade correta.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.count()
        == 3
    )


def test_get_all() -> None:
    """
    Deve retornar todos
    os destinos.
    """

    repository = (
        create_repository()
    )

    destinations = (
        repository.get_all()
    )

    assert (
        len(destinations)
        == 3
    )


def test_get_by_name() -> None:
    """
    Deve localizar um
    destino pelo nome.
    """

    repository = (
        create_repository()
    )

    destination = (
        repository.get_by_name(
            "Monitor Vocal",
        )
    )

    assert (
        destination.name
        == "Monitor Vocal"
    )


def test_get_by_name_not_found(
) -> None:
    """
    Deve retornar None
    quando não encontrar.
    """

    repository = (
        create_repository()
    )

    destination = (
        repository.get_by_name(
            "Inexistente",
        )
    )

    assert (
        destination
        is None
    )


def test_get_by_type() -> None:
    """
    Deve retornar os
    destinos do tipo.
    """

    repository = (
        create_repository()
    )

    destinations = (
        repository.get_by_type(
            MonitorDestinationType.PASTOR_MONITOR,
        )
    )

    assert (
        len(destinations)
        == 3
    )


def test_clear() -> None:
    """
    Deve remover todos
    os destinos.
    """

    repository = (
        create_repository()
    )

    repository.clear()

    assert (
        repository.count()
        == 0
    )


def test_is_empty() -> None:
    """
    Deve informar quando
    estiver vazio.
    """

    repository = (
        MonitorDestinationRepository()
    )

    assert (
        repository.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar quando
    possuir destinos.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.is_empty()
        is False
    )





