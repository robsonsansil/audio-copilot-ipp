"""
Audio Copilot

Testes do
SnapshotBuilder.
"""

from console_snapshot.bus_snapshot import (
    BusSnapshot,
)
from console_snapshot.channel_snapshot import (
    ChannelSnapshot,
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
from console_snapshot.snapshot_builder import (
    SnapshotBuilder,
)
from console_snapshot.snapshot_metadata import (
    SnapshotMetadata,
)
from console_snapshot.snapshot_state import (
    SnapshotState,
)
from console_snapshot.fx_snapshot import (
    FxSnapshot,
)


def test_default_snapshot() -> None:
    """
    Deve criar um
    snapshot vazio.
    """

    builder = (
        SnapshotBuilder()
    )

    assert (
        builder.snapshot.state
        == SnapshotState.EMPTY
    )


def test_begin() -> None:
    """
    Deve iniciar a
    construção do
    snapshot.
    """

    builder = (
        SnapshotBuilder()
    )

    builder.begin()

    assert (
        builder.snapshot.state
        == SnapshotState.BUILDING
    )


def test_set_metadata() -> None:
    """
    Deve definir os
    metadados.
    """

    builder = (
        SnapshotBuilder()
    )

    metadata = (
        SnapshotMetadata()
    )

    builder.set_metadata(
        metadata,
    )

    assert (
        builder.snapshot.metadata
        is metadata
    )


def test_add_channel() -> None:
    """
    Deve adicionar um
    canal.
    """

    builder = (
        SnapshotBuilder()
    )

    channel = (
        ChannelSnapshot()
    )

    builder.add_channel(
        "CH01",
        channel,
    )

    assert (
        builder.snapshot.channels[
            "CH01"
        ]
        is channel
    )


def test_add_bus() -> None:
    """
    Deve adicionar um
    bus.
    """

    builder = (
        SnapshotBuilder()
    )

    bus = (
        BusSnapshot()
    )

    builder.add_bus(
        "BUS1",
        bus,
    )

    assert (
        builder.snapshot.buses[
            "BUS1"
        ]
        is bus
    )


def test_add_fx() -> None:
    """
    Deve adicionar um
    FX.
    """

    builder = (
        SnapshotBuilder()
    )

    fx = (
        FxSnapshot()
    )

    builder.add_fx(
        "FX1",
        fx,
    )

    assert (
        builder.snapshot.fx[
            "FX1"
        ]
        is fx
    )


def test_add_processor() -> None:
    """
    Deve adicionar um
    processador.
    """

    builder = (
        SnapshotBuilder()
    )

    processor = (
        ProcessorSnapshot()
    )

    builder.add_processor(
        "PROC1",
        processor,
    )

    assert (
        builder.snapshot.processors[
            "PROC1"
        ]
        is processor
    )


def test_set_routing() -> None:
    """
    Deve definir o
    roteamento.
    """

    builder = (
        SnapshotBuilder()
    )

    routing = (
        RoutingSnapshot()
    )

    builder.set_routing(
        routing,
    )

    assert (
        builder.snapshot.routing
        is routing
    )


def test_add_scene() -> None:
    """
    Deve adicionar uma
    cena.
    """

    builder = (
        SnapshotBuilder()
    )

    scene = (
        SceneSnapshot()
    )

    builder.add_scene(
        "Culto",
        scene,
    )

    assert (
        builder.snapshot.scenes[
            "Culto"
        ]
        is scene
    )


def test_set_global() -> None:
    """
    Deve definir um
    parâmetro global.
    """

    builder = (
        SnapshotBuilder()
    )

    builder.set_global(
        "sample_rate",
        48000,
    )

    assert (
        builder.snapshot.globals[
            "sample_rate"
        ]
        == 48000
    )


def test_set_metadata_value() -> None:
    """
    Deve definir um
    metadado extra.
    """

    builder = (
        SnapshotBuilder()
    )

    builder.set_metadata_value(
        "version",
        "1.0",
    )

    assert (
        builder.snapshot.metadata_extra[
            "version"
        ]
        == "1.0"
    )


def test_finish() -> None:
    """
    Deve finalizar a
    construção do
    snapshot.
    """

    builder = (
        SnapshotBuilder()
    )

    builder.begin()

    snapshot = (
        builder.finish()
    )

    assert (
        snapshot.state
        == SnapshotState.READY
    )

    assert (
        snapshot
        is builder.snapshot
    )


def test_reset() -> None:
    """
    Deve reiniciar a
    construção.
    """

    builder = (
        SnapshotBuilder()
    )

    builder.add_channel(
        "CH01",
        ChannelSnapshot(),
    )

    builder.begin()

    builder.reset()

    assert (
        builder.snapshot.state
        == SnapshotState.EMPTY
    )

    assert (
        builder.snapshot.channels
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    builder = (
        SnapshotBuilder()
    )

    assert isinstance(
        builder,
        SnapshotBuilder,
    )


