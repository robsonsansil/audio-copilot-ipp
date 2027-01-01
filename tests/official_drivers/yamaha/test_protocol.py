"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for console protocol.
"""

from src.official_drivers.yamaha.constants import (
    DEFAULT_PROTOCOL,
    MANUFACTURER,
)
from src.official_drivers.yamaha.protocol import (
    YamahaProtocol,
)


def test_default_values() -> None:
    """
    Deve criar o protocolo com os valores padrão.
    """

    protocol = YamahaProtocol()

    assert protocol.manufacturer == MANUFACTURER
    assert protocol.name == DEFAULT_PROTOCOL
    assert protocol.version == "1.0"


def test_protocol_name() -> None:
    """
    Deve retornar o nome do protocolo.
    """

    protocol = YamahaProtocol()

    assert protocol.protocol_name() == DEFAULT_PROTOCOL


def test_protocol_version() -> None:
    """
    Deve retornar a versão do protocolo.
    """

    protocol = YamahaProtocol()

    assert protocol.protocol_version() == "1.0"


def test_is_supported() -> None:
    """
    Deve indicar que o protocolo é suportado.
    """

    protocol = YamahaProtocol()

    assert protocol.is_supported() is True


def test_repr() -> None:
    """
    Deve gerar a representação textual correta.
    """

    protocol = YamahaProtocol()

    assert repr(protocol) == (
        "YamahaProtocol("
        f"manufacturer='{MANUFACTURER}', "
        f"protocol='{DEFAULT_PROTOCOL}', "
        "version='1.0')"
    )

