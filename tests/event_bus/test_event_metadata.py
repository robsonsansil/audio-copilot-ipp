"""
Testes do
EventMetadata.
"""

from event_bus.event_metadata import (
    EventMetadata,
)


def test_create_empty() -> None:
    """
    Deve criar
    vazio.
    """

    metadata = (
        EventMetadata()
    )

    assert (
        metadata.is_empty
        is True
    )


def test_total_default() -> None:
    """
    Total deve
    iniciar em
    zero.
    """

    metadata = (
        EventMetadata()
    )

    assert (
        metadata.total
        == 0
    )


def test_add() -> None:
    """
    Deve adicionar
    item.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "channel",
        "CH01",
    )

    assert (
        metadata.total
        == 1
    )


def test_get() -> None:
    """
    Deve obter
    item.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "gain",
        10.5,
    )

    assert (
        metadata.get(
            "gain",
        )
        == 10.5
    )


def test_get_default() -> None:
    """
    Deve retornar
    padrão.
    """

    metadata = (
        EventMetadata()
    )

    assert (
        metadata.get(
            "x",
            123,
        )
        == 123
    )


def test_contains_true() -> None:
    """
    Deve localizar
    chave.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "mute",
        True,
    )

    assert (
        metadata.contains(
            "mute",
        )
        is True
    )


def test_contains_false() -> None:
    """
    Não deve
    localizar.
    """

    metadata = (
        EventMetadata()
    )

    assert (
        metadata.contains(
            "mute",
        )
        is False
    )


def test_remove() -> None:
    """
    Deve remover
    item.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "eq",
        "ON",
    )

    metadata.remove(
        "eq",
    )

    assert (
        metadata.total
        == 0
    )


def test_clear() -> None:
    """
    Deve limpar
    tudo.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "a",
        1,
    )

    metadata.add(
        "b",
        2,
    )

    metadata.clear()

    assert (
        metadata.is_empty
        is True
    )


def test_update() -> None:
    """
    Deve atualizar
    itens.
    """

    metadata = (
        EventMetadata()
    )

    metadata.update(
        {
            "gain": 5,
            "mute": True,
        }
    )

    assert (
        metadata.total
        == 2
    )


def test_copy() -> None:
    """
    Deve copiar
    objeto.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "channel",
        "CH02",
    )

    copied = (
        metadata.copy()
    )

    assert (
        copied
        is not metadata
    )

    assert (
        copied.values
        == metadata.values
    )


def test_copy_independent() -> None:
    """
    Cópia deve ser
    independente.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "gain",
        5,
    )

    copied = (
        metadata.copy()
    )

    copied.add(
        "mute",
        True,
    )

    assert (
        metadata.total
        == 1
    )

    assert (
        copied.total
        == 2
    )


def test_is_empty_false() -> None:
    """
    Não deve estar
    vazio.
    """

    metadata = (
        EventMetadata()
    )

    metadata.add(
        "key",
        "value",
    )

    assert (
        metadata.is_empty
        is False
    )


