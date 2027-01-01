"""
Audio Copilot

Testes do
BusSnapshot.
"""

from console_snapshot.bus_snapshot import (
    BusSnapshot,
)


def test_default_bus_id() -> None:
    """
    Deve iniciar com
    identificador
    igual a zero.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.bus_id
        == 0
    )


def test_default_name() -> None:
    """
    Deve iniciar sem
    nome.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.name
        == ""
    )


def test_default_enabled() -> None:
    """
    Deve iniciar
    habilitado.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.enabled
        is True
    )


def test_default_mute() -> None:
    """
    Deve iniciar
    desmutado.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.mute
        is False
    )


def test_default_stereo() -> None:
    """
    Deve iniciar em
    modo mono.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.stereo
        is False
    )


def test_default_fader() -> None:
    """
    Deve iniciar com
    fader igual a
    zero.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.fader
        == 0.0
    )


def test_default_pan() -> None:
    """
    Deve iniciar com
    pan central.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.pan
        == 0.0
    )


def test_default_delay() -> None:
    """
    Deve iniciar sem
    delay.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.delay_ms
        == 0.0
    )


def test_default_color() -> None:
    """
    Deve iniciar sem
    cor.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.color
        == ""
    )


def test_default_eq() -> None:
    """
    Deve iniciar sem
    EQ.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.eq
        == {}
    )


def test_default_compressor() -> None:
    """
    Deve iniciar sem
    compressor.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.compressor
        == {}
    )


def test_default_limiter() -> None:
    """
    Deve iniciar sem
    limiter.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.limiter
        == {}
    )


def test_default_outputs() -> None:
    """
    Deve iniciar sem
    saídas.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.outputs
        == {}
    )


def test_default_metadata() -> None:
    """
    Deve iniciar sem
    metadados.
    """

    bus = (
        BusSnapshot()
    )

    assert (
        bus.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve permitir
    valores
    personalizados.
    """

    bus = (
        BusSnapshot(
            bus_id=2,
            name="Aux 1",
            enabled=False,
            mute=True,
            stereo=True,
            fader=-10.0,
            pan=25.0,
            delay_ms=8.5,
            color="green",
            eq={
                "high": 2,
            },
            compressor={
                "ratio": "4:1",
            },
            limiter={
                "threshold": -2,
            },
            outputs={
                "Out1": True,
            },
            metadata={
                "monitor": True,
            },
        )
    )

    assert (
        bus.bus_id
        == 2
    )

    assert (
        bus.name
        == "Aux 1"
    )

    assert (
        bus.enabled
        is False
    )

    assert (
        bus.mute
        is True
    )

    assert (
        bus.stereo
        is True
    )

    assert (
        bus.fader
        == -10.0
    )

    assert (
        bus.pan
        == 25.0
    )

    assert (
        bus.delay_ms
        == 8.5
    )

    assert (
        bus.color
        == "green"
    )

    assert (
        bus.eq
        == {
            "high": 2,
        }
    )

    assert (
        bus.compressor
        == {
            "ratio": "4:1",
        }
    )

    assert (
        bus.limiter
        == {
            "threshold": -2,
        }
    )

    assert (
        bus.outputs
        == {
            "Out1": True,
        }
    )

    assert (
        bus.metadata
        == {
            "monitor": True,
        }
    )


def test_reset() -> None:
    """
    Deve restaurar os
    valores padrão.
    """

    bus = (
        BusSnapshot(
            name="Main",
            enabled=False,
            mute=True,
            stereo=True,
            fader=-6.0,
            pan=15.0,
            delay_ms=10.0,
            color="blue",
        )
    )

    bus.eq[
        "low"
    ] = -3

    bus.compressor[
        "ratio"
    ] = "3:1"

    bus.limiter[
        "threshold"
    ] = -1

    bus.outputs[
        "LR"
    ] = True

    bus.metadata[
        "test"
    ] = True

    bus.reset()

    assert (
        bus.name
        == ""
    )

    assert (
        bus.enabled
        is True
    )

    assert (
        bus.mute
        is False
    )

    assert (
        bus.stereo
        is False
    )

    assert (
        bus.fader
        == 0.0
    )

    assert (
        bus.pan
        == 0.0
    )

    assert (
        bus.delay_ms
        == 0.0
    )

    assert (
        bus.color
        == ""
    )

    assert (
        bus.eq
        == {}
    )

    assert (
        bus.compressor
        == {}
    )

    assert (
        bus.limiter
        == {}
    )

    assert (
        bus.outputs
        == {}
    )

    assert (
        bus.metadata
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    bus = (
        BusSnapshot()
    )

    assert isinstance(
        bus,
        BusSnapshot,
    )


