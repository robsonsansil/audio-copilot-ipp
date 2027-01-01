"""
Audio Copilot

Testes do
PollingBatch.
"""

from polling.polling_batch import (
    PollingBatch,
)


def test_create_batch() -> None:
    """
    Deve criar um
    lote vazio.
    """

    batch = (
        PollingBatch()
    )

    assert (
        batch.is_empty()
        is True
    )


def test_add_command() -> None:
    """
    Deve adicionar
    um comando ao
    lote.
    """

    batch = (
        PollingBatch()
    )

    batch.add(
        "GET CH 1",
    )

    assert (
        batch.size
        == 1
    )

    assert (
        batch.contains(
            "GET CH 1",
        )
        is True
    )


def test_not_add_duplicate_command() -> None:
    """
    Não deve permitir
    comandos
    duplicados.
    """

    batch = (
        PollingBatch()
    )

    batch.add(
        "GET CH 1",
    )

    batch.add(
        "GET CH 1",
    )

    assert (
        batch.size
        == 1
    )


def test_extend_commands() -> None:
    """
    Deve adicionar
    vários comandos.
    """

    batch = (
        PollingBatch()
    )

    batch.extend(
        [
            "GET CH 1",
            "GET CH 2",
            "GET CH 3",
        ],
    )

    assert (
        batch.size
        == 3
    )


def test_extend_ignore_duplicates() -> None:
    """
    Deve ignorar
    comandos
    repetidos.
    """

    batch = (
        PollingBatch()
    )

    batch.extend(
        [
            "GET CH 1",
            "GET CH 2",
        ],
    )

    batch.extend(
        [
            "GET CH 2",
            "GET CH 3",
        ],
    )

    assert (
        batch.size
        == 3
    )


def test_remove_existing_command() -> None:
    """
    Deve remover
    comando
    existente.
    """

    batch = (
        PollingBatch()
    )

    batch.add(
        "GET CH 1",
    )

    removed = (
        batch.remove(
            "GET CH 1",
        )
    )

    assert (
        removed
        is True
    )

    assert (
        batch.is_empty()
        is True
    )


def test_remove_missing_command() -> None:
    """
    Deve retornar
    False quando o
    comando não
    existir.
    """

    batch = (
        PollingBatch()
    )

    removed = (
        batch.remove(
            "GET CH 1",
        )
    )

    assert (
        removed
        is False
    )


def test_contains() -> None:
    """
    Deve verificar
    corretamente a
    existência de um
    comando.
    """

    batch = (
        PollingBatch()
    )

    batch.add(
        "GET AUX 1",
    )

    assert (
        batch.contains(
            "GET AUX 1",
        )
        is True
    )

    assert (
        batch.contains(
            "GET AUX 2",
        )
        is False
    )


def test_build() -> None:
    """
    Deve retornar um
    lote imutável.
    """

    batch = (
        PollingBatch()
    )

    batch.extend(
        [
            "GET CH 1",
            "GET CH 2",
        ],
    )

    commands = (
        batch.build()
    )

    assert isinstance(
        commands,
        tuple,
    )

    assert (
        commands
        == (
            "GET CH 1",
            "GET CH 2",
        )
    )


def test_clear() -> None:
    """
    Deve limpar o
    lote.
    """

    batch = (
        PollingBatch()
    )

    batch.extend(
        [
            "GET CH 1",
            "GET CH 2",
        ],
    )

    batch.clear()

    assert (
        batch.is_empty()
        is True
    )

    assert (
        batch.size
        == 0
    )


def test_commands_returns_copy() -> None:
    """
    Deve retornar
    uma cópia da
    lista interna.
    """

    batch = (
        PollingBatch()
    )

    batch.add(
        "GET CH 1",
    )

    commands = (
        batch.commands
    )

    commands.append(
        "GET CH 2",
    )

    assert (
        batch.size
        == 1
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    batch = (
        PollingBatch()
    )

    assert isinstance(
        batch,
        PollingBatch,
    )


