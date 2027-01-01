"""
Tests

Official Driver Plugin
Midas

OSC packet builder.
"""

from src.official_drivers.midas.protocol.packet_builder import (
    MidasPacketBuilder,
)


def test_default_values() -> None:
    """
    Deve criar o construtor com os valores padrão.
    """

    builder = MidasPacketBuilder()

    assert builder.encoding == "utf-8"


def test_build_without_arguments() -> None:
    """
    Deve construir um pacote contendo apenas o endereço.
    """

    builder = MidasPacketBuilder()

    packet = builder.build("/xremote")

    assert packet == b"/xremote"


def test_build_with_arguments() -> None:
    """
    Deve construir um pacote contendo endereço e argumentos.
    """

    builder = MidasPacketBuilder()

    packet = builder.build(
        "/ch/01/mix/fader",
        0.75,
        True,
        "main",
    )

    assert packet == (
        b"/ch/01/mix/fader 0.75 True main"
    )


def test_build_bundle() -> None:
    """
    Deve construir um bundle contendo vários pacotes.
    """

    builder = MidasPacketBuilder()

    packet1 = builder.build("/a", 1)
    packet2 = builder.build("/b", 2)

    bundle = builder.build_bundle(
        packet1,
        packet2,
    )

    assert bundle == b"/a 1\n/b 2"


def test_decode() -> None:
    """
    Deve decodificar um pacote para texto.
    """

    builder = MidasPacketBuilder()

    packet = builder.build(
        "/config/name",
        "Audio Copilot",
    )

    assert (
        builder.decode(packet)
        == "/config/name Audio Copilot"
    )


def test_packet_size() -> None:
    """
    Deve retornar o tamanho do pacote.
    """

    builder = MidasPacketBuilder()

    packet = builder.build("/test", 123)

    assert builder.packet_size(packet) == len(packet)


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    builder = MidasPacketBuilder()

    assert repr(builder) == (
        "MidasPacketBuilder("
        "encoding='utf-8')"
    )
