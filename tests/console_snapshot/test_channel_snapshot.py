"""
Audio Copilot

Testes do
ChannelSnapshot.
"""

from console_snapshot.channel_snapshot import (
    ChannelSnapshot,
)


def test_default_channel_id() -> None:
    """
    Deve iniciar com
    identificador
    igual a zero.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.channel_id
        == 0
    )


def test_default_name() -> None:
    """
    Deve iniciar sem
    nome.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.name
        == ""
    )


def test_default_enabled() -> None:
    """
    Deve iniciar
    habilitado.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.enabled
        is True
    )


def test_default_mute() -> None:
    """
    Deve iniciar
    desmutado.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.mute
        is False
    )


def test_default_solo() -> None:
    """
    Deve iniciar
    sem solo.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.solo
        is False
    )


def test_default_phantom() -> None:
    """
    Deve iniciar
    sem phantom.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.phantom
        is False
    )


def test_default_polarity() -> None:
    """
    Deve iniciar
    sem inversão de
    polaridade.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.polarity
        is False
    )


def test_default_gain() -> None:
    """
    Deve iniciar com
    ganho igual a
    zero.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.gain
        == 0.0
    )


def test_default_trim() -> None:
    """
    Deve iniciar com
    trim igual a
    zero.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.trim
        == 0.0
    )


def test_default_fader() -> None:
    """
    Deve iniciar com
    fader igual a
    zero.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.fader
        == 0.0
    )


def test_default_pan() -> None:
    """
    Deve iniciar com
    pan central.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.pan
        == 0.0
    )


def test_default_delay() -> None:
    """
    Deve iniciar sem
    delay.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.delay_ms
        == 0.0
    )


def test_default_color() -> None:
    """
    Deve iniciar sem
    cor.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.color
        == ""
    )


def test_default_icon() -> None:
    """
    Deve iniciar sem
    ícone.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.icon
        == ""
    )


def test_default_eq() -> None:
    """
    Deve iniciar sem
    EQ.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.eq
        == {}
    )


def test_default_gate() -> None:
    """
    Deve iniciar sem
    gate.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.gate
        == {}
    )


def test_default_compressor() -> None:
    """
    Deve iniciar sem
    compressor.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.compressor
        == {}
    )


def test_default_sends() -> None:
    """
    Deve iniciar sem
    envios.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.sends
        == {}
    )


def test_default_inserts() -> None:
    """
    Deve iniciar sem
    inserts.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.inserts
        == {}
    )


def test_default_metadata() -> None:
    """
    Deve iniciar sem
    metadados.
    """

    channel = (
        ChannelSnapshot()
    )

    assert (
        channel.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve permitir
    valores
    personalizados.
    """

    channel = (
        ChannelSnapshot(
            channel_id=1,
            name="Voz",
            enabled=False,
            mute=True,
            solo=True,
            phantom=True,
            polarity=True,
            gain=25.0,
            trim=3.0,
            fader=-5.0,
            pan=-20.0,
            delay_ms=12.5,
            color="blue",
            icon="mic",
            eq={"low": -3},
            gate={"threshold": -40},
            compressor={"ratio": "3:1"},
            sends={"Aux1": -6.0},
            inserts={"FX1": "Compressor"},
            metadata={"owner": "Louvor"},
        )
    )

    assert (
        channel.channel_id
        == 1
    )

    assert (
        channel.name
        == "Voz"
    )

    assert (
        channel.enabled
        is False
    )

    assert (
        channel.mute
        is True
    )

    assert (
        channel.solo
        is True
    )

    assert (
        channel.phantom
        is True
    )

    assert (
        channel.polarity
        is True
    )

    assert (
        channel.gain
        == 25.0
    )

    assert (
        channel.trim
        == 3.0
    )

    assert (
        channel.fader
        == -5.0
    )

    assert (
        channel.pan
        == -20.0
    )

    assert (
        channel.delay_ms
        == 12.5
    )

    assert (
        channel.color
        == "blue"
    )

    assert (
        channel.icon
        == "mic"
    )

    assert (
        channel.eq
        == {
            "low": -3,
        }
    )

    assert (
        channel.gate
        == {
            "threshold": -40,
        }
    )

    assert (
        channel.compressor
        == {
            "ratio": "3:1",
        }
    )

    assert (
        channel.sends
        == {
            "Aux1": -6.0,
        }
    )

    assert (
        channel.inserts
        == {
            "FX1": "Compressor",
        }
    )

    assert (
        channel.metadata
        == {
            "owner": "Louvor",
        }
    )


def test_reset() -> None:
    """
    Deve restaurar os
    valores padrão.
    """

    channel = (
        ChannelSnapshot(
            name="Canal",
            mute=True,
            solo=True,
            phantom=True,
            polarity=True,
            gain=10.0,
            trim=2.0,
            fader=-3.0,
            pan=15.0,
            delay_ms=5.0,
            color="red",
            icon="guitar",
        )
    )

    channel.eq[
        "band1"
    ] = -3

    channel.gate[
        "threshold"
    ] = -40

    channel.compressor[
        "ratio"
    ] = "2:1"

    channel.sends[
        "Aux1"
    ] = -6

    channel.inserts[
        "FX1"
    ] = "Delay"

    channel.metadata[
        "test"
    ] = True

    channel.reset()

    assert (
        channel.name
        == ""
    )

    assert (
        channel.enabled
        is True
    )

    assert (
        channel.mute
        is False
    )

    assert (
        channel.solo
        is False
    )

    assert (
        channel.phantom
        is False
    )

    assert (
        channel.polarity
        is False
    )

    assert (
        channel.gain
        == 0.0
    )

    assert (
        channel.trim
        == 0.0
    )

    assert (
        channel.fader
        == 0.0
    )

    assert (
        channel.pan
        == 0.0
    )

    assert (
        channel.delay_ms
        == 0.0
    )

    assert (
        channel.color
        == ""
    )

    assert (
        channel.icon
        == ""
    )

    assert (
        channel.eq
        == {}
    )

    assert (
        channel.gate
        == {}
    )

    assert (
        channel.compressor
        == {}
    )

    assert (
        channel.sends
        == {}
    )

    assert (
        channel.inserts
        == {}
    )

    assert (
        channel.metadata
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    channel = (
        ChannelSnapshot()
    )

    assert isinstance(
        channel,
        ChannelSnapshot,
    )


