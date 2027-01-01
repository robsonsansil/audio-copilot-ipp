"""
Audio Copilot

Testes da
ConsoleSnapshot.
"""

from datetime import (
    datetime,
)

from polling.console_snapshot import (
    ConsoleSnapshot,
)


def test_create_snapshot() -> None:
    """
    Deve criar uma
    instância válida.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert isinstance(
        snapshot,
        ConsoleSnapshot,
    )


def test_default_timestamp() -> None:
    """
    Deve criar um
    timestamp
    automaticamente.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert isinstance(
        snapshot.timestamp,
        datetime,
    )


def test_default_collections() -> None:
    """
    Deve iniciar todas
    as coleções
    vazias.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.channels
        == {}
    )

    assert (
        snapshot.buses
        == {}
    )

    assert (
        snapshot.effects
        == {}
    )

    assert (
        snapshot.routing
        == {}
    )

    assert (
        snapshot.scenes
        == {}
    )

    assert (
        snapshot.snapshots
        == {}
    )

    assert (
        snapshot.system
        == {}
    )

    assert (
        snapshot.metadata
        == {}
    )


def test_total_channels() -> None:
    """
    Deve retornar a
    quantidade de
    canais.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.channels[
        "CH01"
    ] = object()

    snapshot.channels[
        "CH02"
    ] = object()

    assert (
        snapshot.total_channels
        == 2
    )


def test_total_buses() -> None:
    """
    Deve retornar a
    quantidade de
    buses.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.buses[
        "AUX1"
    ] = object()

    snapshot.buses[
        "AUX2"
    ] = object()

    snapshot.buses[
        "FX1"
    ] = object()

    assert (
        snapshot.total_buses
        == 3
    )


def test_total_effects() -> None:
    """
    Deve retornar a
    quantidade de
    efeitos.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.effects[
        "Reverb"
    ] = object()

    assert (
        snapshot.total_effects
        == 1
    )


def test_total_routes() -> None:
    """
    Deve retornar a
    quantidade de
    rotas.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.routing[
        "Input1"
    ] = object()

    snapshot.routing[
        "Input2"
    ] = object()

    assert (
        snapshot.total_routes
        == 2
    )


def test_is_empty_true() -> None:
    """
    Deve indicar que o
    snapshot está
    vazio.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.is_empty()
        is True
    )


def test_is_empty_false() -> None:
    """
    Deve indicar que o
    snapshot possui
    informações.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.channels[
        "CH01"
    ] = object()

    assert (
        snapshot.is_empty()
        is False
    )


def test_clear() -> None:
    """
    Deve remover todas
    as informações.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.channels[
        "CH01"
    ] = object()

    snapshot.buses[
        "AUX1"
    ] = object()

    snapshot.effects[
        "FX1"
    ] = object()

    snapshot.routing[
        "ROUTE"
    ] = object()

    snapshot.metadata[
        "Console"
    ] = "Ui24R"

    snapshot.clear()

    assert (
        snapshot.is_empty()
        is True
    )

    assert (
        snapshot.metadata
        == {}
    )


def test_copy() -> None:
    """
    Deve criar uma
    cópia
    independente.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.channels[
        "CH01"
    ] = {
        "gain": 20,
    }

    snapshot.metadata[
        "console"
    ] = "Ui24R"

    copied = (
        snapshot.copy()
    )

    assert (
        copied
        is not snapshot
    )

    assert (
        copied.channels
        == snapshot.channels
    )

    assert (
        copied.metadata
        == snapshot.metadata
    )


def test_copy_is_independent() -> None:
    """
    Alterações na
    cópia não devem
    modificar o
    original.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.channels[
        "CH01"
    ] = object()

    copied = (
        snapshot.copy()
    )

    copied.channels[
        "CH02"
    ] = object()

    assert (
        snapshot.total_channels
        == 1
    )

    assert (
        copied.total_channels
        == 2
    )


