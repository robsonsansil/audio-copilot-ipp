"""
Audio Copilot

Testes do
SnapshotMetadata.
"""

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

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.state
        == SnapshotState.EMPTY
    )


def test_default_timestamp() -> None:
    """
    Não deve possuir
    timestamp.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.timestamp
        is None
    )


def test_default_console_model() -> None:
    """
    Deve iniciar sem
    modelo.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.console_model
        == ""
    )


def test_default_firmware() -> None:
    """
    Deve iniciar sem
    firmware.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.firmware
        == ""
    )


def test_default_serial() -> None:
    """
    Deve iniciar sem
    número de série.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.serial
        == ""
    )


def test_default_poll_number() -> None:
    """
    Deve iniciar sem
    leituras.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.poll_number
        == 0
    )


def test_default_cycle_number() -> None:
    """
    Deve iniciar sem
    ciclos.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.cycle_number
        == 0
    )


def test_default_latency() -> None:
    """
    Deve iniciar com
    latência zero.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.latency_ms
        == 0.0
    )


def test_default_elapsed() -> None:
    """
    Deve iniciar com
    tempo zero.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.elapsed_ms
        == 0.0
    )


def test_default_metadata() -> None:
    """
    Deve iniciar com
    metadados vazios.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert (
        metadata.metadata
        == {}
    )


def test_start_build() -> None:
    """
    Deve iniciar a
    construção do
    snapshot.
    """

    metadata = (
        SnapshotMetadata()
    )

    metadata.start_build()

    assert (
        metadata.state
        == SnapshotState.BUILDING
    )

    assert (
        metadata.timestamp
        is not None
    )


def test_finish_build() -> None:
    """
    Deve finalizar a
    construção do
    snapshot.
    """

    metadata = (
        SnapshotMetadata()
    )

    metadata.finish_build()

    assert (
        metadata.state
        == SnapshotState.READY
    )


def test_invalidate() -> None:
    """
    Deve marcar o
    snapshot como
    inválido.
    """

    metadata = (
        SnapshotMetadata()
    )

    metadata.invalidate()

    assert (
        metadata.state
        == SnapshotState.INVALID
    )


def test_mark_stale() -> None:
    """
    Deve marcar o
    snapshot como
    desatualizado.
    """

    metadata = (
        SnapshotMetadata()
    )

    metadata.mark_stale()

    assert (
        metadata.state
        == SnapshotState.STALE
    )


def test_next_poll() -> None:
    """
    Deve incrementar
    o contador de
    leituras.
    """

    metadata = (
        SnapshotMetadata()
    )

    metadata.next_poll()

    assert (
        metadata.poll_number
        == 1
    )


def test_next_cycle() -> None:
    """
    Deve incrementar
    o contador de
    ciclos.
    """

    metadata = (
        SnapshotMetadata()
    )

    metadata.next_cycle()

    assert (
        metadata.cycle_number
        == 1
    )


def test_reset() -> None:
    """
    Deve restaurar o
    estado inicial.
    """

    metadata = (
        SnapshotMetadata()
    )

    metadata.start_build()

    metadata.console_model = (
        "Ui24R"
    )

    metadata.firmware = (
        "3.4"
    )

    metadata.serial = (
        "ABC123"
    )

    metadata.next_poll()

    metadata.next_cycle()

    metadata.latency_ms = (
        5.2
    )

    metadata.elapsed_ms = (
        15.8
    )

    metadata.metadata[
        "teste"
    ] = True

    metadata.reset()

    assert (
        metadata.state
        == SnapshotState.EMPTY
    )

    assert (
        metadata.timestamp
        is None
    )

    assert (
        metadata.console_model
        == ""
    )

    assert (
        metadata.firmware
        == ""
    )

    assert (
        metadata.serial
        == ""
    )

    assert (
        metadata.poll_number
        == 0
    )

    assert (
        metadata.cycle_number
        == 0
    )

    assert (
        metadata.latency_ms
        == 0.0
    )

    assert (
        metadata.elapsed_ms
        == 0.0
    )

    assert (
        metadata.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve permitir
    valores
    personalizados.
    """

    metadata = (
        SnapshotMetadata(
            state=SnapshotState.READY,
            console_model="Ui24R",
            firmware="3.5",
            serial="XYZ999",
            poll_number=12,
            cycle_number=7,
            latency_ms=8.4,
            elapsed_ms=14.9,
            metadata={
                "rack": 1,
            },
        )
    )

    assert (
        metadata.state
        == SnapshotState.READY
    )

    assert (
        metadata.console_model
        == "Ui24R"
    )

    assert (
        metadata.firmware
        == "3.5"
    )

    assert (
        metadata.serial
        == "XYZ999"
    )

    assert (
        metadata.poll_number
        == 12
    )

    assert (
        metadata.cycle_number
        == 7
    )

    assert (
        metadata.latency_ms
        == 8.4
    )

    assert (
        metadata.elapsed_ms
        == 14.9
    )

    assert (
        metadata.metadata
        == {
            "rack": 1,
        }
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    metadata = (
        SnapshotMetadata()
    )

    assert isinstance(
        metadata,
        SnapshotMetadata,
    )


