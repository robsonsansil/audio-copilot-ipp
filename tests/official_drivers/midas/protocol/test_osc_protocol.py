"""
Tests

Official Driver Plugin
Midas

OSC protocol.
"""

from src.official_drivers.midas.protocol.osc_protocol import (
    MidasOscProtocol,
)


def test_default_values() -> None:
    """
    Deve criar o protocolo com os valores padrão.
    """

    protocol = MidasOscProtocol()

    assert protocol.name == "Open Sound Control"
    assert protocol.version == "1.0"
    assert protocol.transport == "UDP"
    assert protocol.port == 10023
    assert protocol.encoding == "UTF-8"
    assert protocol.enabled is True
    assert protocol.supports_bundles is True
    assert protocol.supports_typetags is True


def test_endpoint() -> None:
    """
    Deve retornar o endpoint padrão.
    """

    protocol = MidasOscProtocol()

    assert protocol.endpoint() == "UDP:10023"


def test_is_enabled() -> None:
    """
    Deve indicar quando o protocolo está habilitado.
    """

    protocol = MidasOscProtocol()

    assert protocol.is_enabled() is True


def test_supports_bundle_messages() -> None:
    """
    Deve informar suporte a OSC Bundles.
    """

    protocol = MidasOscProtocol()

    assert protocol.supports_bundle_messages() is True


def test_supports_type_tags() -> None:
    """
    Deve informar suporte a OSC Type Tags.
    """

    protocol = MidasOscProtocol()

    assert protocol.supports_type_tags() is True


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    protocol = MidasOscProtocol()

    assert repr(protocol) == (
        "MidasOscProtocol("
        "name='Open Sound Control', "
        "transport='UDP', "
        "port=10023, "
        "enabled=True)"
    )
