"""
Testes do AudioBusRepository.
"""

from routing.audio_bus_repository import (
    AudioBusRepository,
)
from routing.aux_bus import (
    AuxBus,
)
from routing.main_bus import (
    MainBus,
)


def create_repository() -> AudioBusRepository:
    """
    Cria um repositório para
    os testes.
    """

    repository = (
        AudioBusRepository()
    )

    repository.add(
        MainBus(
            index=0,
            name="Main LR",
        )
    )

    repository.add(
        AuxBus(
            index=1,
            name="Aux 1",
        )
    )

    repository.add(
        AuxBus(
            index=2,
            name="Aux 2",
        )
    )

    return repository


def test_add() -> None:
    """
    Deve adicionar um
    barramento.
    """

    repository = (
        AudioBusRepository()
    )

    bus = MainBus(
        index=0,
        name="Main LR",
    )

    repository.add(
        bus,
    )

    assert (
        repository.count()
        == 1
    )


def test_count() -> None:
    """
    Deve retornar a
    quantidade de
    barramentos.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.count()
        == 3
    )


def test_all() -> None:
    """
    Deve retornar todos os
    barramentos.
    """

    repository = (
        create_repository()
    )

    buses = (
        repository.get_all()
    )

    assert (
        len(
            buses,
        )
        == 3
    )


def test_get_by_name() -> None:
    """
    Deve localizar um
    barramento pelo nome.
    """

    repository = (
        create_repository()
    )

    bus = (
        repository.get_by_name(
            "Aux 1",
        )
    )

    assert (
        bus is not None
    )

    assert (
        bus.name
        == "Aux 1"
    )


def test_get_unknown_name() -> None:
    """
    Deve retornar None
    quando o nome não
    existir.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.get_by_name(
            "Aux 99",
        )
        is None
    )


def test_get_by_index() -> None:
    """
    Deve localizar um
    barramento pelo índice.
    """

    repository = (
        create_repository()
    )

    bus = (
        repository.get_by_index(
            2,
        )
    )

    assert (
        bus is not None
    )

    assert (
        bus.name
        == "Aux 2"
    )


def test_get_unknown_index() -> None:
    """
    Deve retornar None
    quando o índice não
    existir.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.get_by_index(
            99,
        )
        is None
    )


def test_clear() -> None:
    """
    Deve remover todos os
    barramentos.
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
    o repositório estiver
    vazio.
    """

    repository = (
        AudioBusRepository()
    )

    assert (
        repository.count()
        == 0
    )


def test_is_not_empty() -> None:
    """
    Deve informar quando
    existir ao menos um
    barramento.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.count()
        > 0
    )





