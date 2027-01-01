"""
Audio Copilot

Testes do
ConsoleSnapshot.
"""

from console_snapshot.bus_snapshot import (
    BusSnapshot,
)
from console_snapshot.channel_snapshot import (
    ChannelSnapshot,
)
from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
)
from console_snapshot.fx_snapshot import (
    FxSnapshot,
)
from console_snapshot.processor_snapshot import (
    ProcessorSnapshot,
)
from console_snapshot.routing_snapshot import (
    RoutingSnapshot,
)
from console_snapshot.scene_snapshot import (
    SceneSnapshot,
)
from console_snapshot.snapshot_metadata import (
    SnapshotMetadata,
)
from console_snapshot.snapshot_state import (
    SnapshotState,
)


def test_default_state() -> None:
    """
    Deve iniciar no
    estado EMPTY.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.state
        == SnapshotState.EMPTY
    )


def test_default_metadata() -> None:
    """
    Deve criar os
    metadados.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert isinstance(
        snapshot.metadata,
        SnapshotMetadata,
    )


def test_default_channels() -> None:
    """
    Deve iniciar sem
    canais.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.channels
        == {}
    )


def test_default_buses() -> None:
    """
    Deve iniciar sem
    buses.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.buses
        == {}
    )


def test_default_fx() -> None:
    """
    Deve iniciar sem
    FX.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.fx
        == {}
    )


def test_default_processors() -> None:
    """
    Deve iniciar sem
    processadores.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.processors
        == {}
    )


def test_default_routing() -> None:
    """
    Deve criar o
    roteamento.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert isinstance(
        snapshot.routing,
        RoutingSnapshot,
    )


def test_default_scenes() -> None:
    """
    Deve iniciar sem
    cenas.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.scenes
        == {}
    )


def test_default_globals() -> None:
    """
    Deve iniciar sem
    parâmetros
    globais.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.globals
        == {}
    )


def test_default_metadata_extra() -> None:
    """
    Deve iniciar sem
    metadados
    extras.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert (
        snapshot.metadata_extra
        == {}
    )


def test_counts() -> None:
    """
    Deve calcular a
    quantidade de
    objetos do
    snapshot.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.channels[
        "CH01"
    ] = (
        ChannelSnapshot()
    )

    snapshot.channels[
        "CH02"
    ] = (
        ChannelSnapshot()
    )

    snapshot.buses[
        "BUS1"
    ] = (
        BusSnapshot()
    )

    snapshot.fx[
        "FX1"
    ] = (
        FxSnapshot()
    )

    snapshot.processors[
        "PROC1"
    ] = (
        ProcessorSnapshot()
    )

    snapshot.scenes[
        "SCENE1"
    ] = (
        SceneSnapshot()
    )

    assert (
        snapshot.channel_count
        == 2
    )

    assert (
        snapshot.bus_count
        == 1
    )

    assert (
        snapshot.fx_count
        == 1
    )

    assert (
        snapshot.processor_count
        == 1
    )

    assert (
        snapshot.scene_count
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar todo
    o snapshot.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.state = (
        SnapshotState.BUILDING
    )

    snapshot.channels[
        "CH01"
    ] = (
        ChannelSnapshot()
    )

    snapshot.buses[
        "BUS1"
    ] = (
        BusSnapshot()
    )

    snapshot.fx[
        "FX1"
    ] = (
        FxSnapshot()
    )

    snapshot.processors[
        "PROC1"
    ] = (
        ProcessorSnapshot()
    )

    snapshot.scenes[
        "SCENE1"
    ] = (
        SceneSnapshot()
    )

    snapshot.globals[
        "sample_rate"
    ] = (
        48000
    )

    snapshot.metadata_extra[
        "test"
    ] = (
        True
    )

    snapshot.clear()

    assert (
        snapshot.state
        == SnapshotState.EMPTY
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
        snapshot.fx
        == {}
    )

    assert (
        snapshot.processors
        == {}
    )

    assert (
        snapshot.scenes
        == {}
    )

    assert (
        snapshot.globals
        == {}
    )

    assert (
        snapshot.metadata_extra
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    snapshot = (
        ConsoleSnapshot()
    )

    assert isinstance(
        snapshot,
        ConsoleSnapshot,
    )


