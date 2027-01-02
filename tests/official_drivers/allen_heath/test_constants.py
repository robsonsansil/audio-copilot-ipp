"""
Audio Copilot

Official Driver
Allen & Heath

Tests for constants.
"""

from src.official_drivers.allen_heath.constants import (
    DEFAULT_DISCOVERY_PORT,
    DEFAULT_ENCODING,
    DEFAULT_PORT,
    DEFAULT_TIMEOUT,
    MANUFACTURER_ID,
    MANUFACTURER_NAME,
    PLUGIN_ID,
    PLUGIN_NAME,
    PROTOCOL_NAME,
    SUPPORTED_TRANSPORTS,
)


def test_manufacturer_name() -> None:
    """
    Deve retornar o nome da fabricante.
    """

    assert MANUFACTURER_NAME == "Allen & Heath"


def test_manufacturer_id() -> None:
    """
    Deve retornar o identificador da fabricante.
    """

    assert MANUFACTURER_ID == "allen_heath"


def test_plugin_id() -> None:
    """
    Deve retornar o identificador do plugin.
    """

    assert PLUGIN_ID == "official.allen_heath"


def test_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    assert PLUGIN_NAME == "Allen & Heath Official Driver"


def test_default_port() -> None:
    """
    Deve retornar a porta padrão.
    """

    assert DEFAULT_PORT == 51325


def test_default_discovery_port() -> None:
    """
    Deve retornar a porta padrão de descoberta.
    """

    assert DEFAULT_DISCOVERY_PORT == 51325


def test_default_timeout() -> None:
    """
    Deve retornar o timeout padrão.
    """

    assert DEFAULT_TIMEOUT == 3.0


def test_default_encoding() -> None:
    """
    Deve retornar o encoding padrão.
    """

    assert DEFAULT_ENCODING == "utf-8"


def test_protocol_name() -> None:
    """
    Deve retornar o nome do protocolo.
    """

    assert PROTOCOL_NAME == "TCP/IP"


def test_supported_transports() -> None:
    """
    Deve retornar os transportes suportados.
    """

    assert SUPPORTED_TRANSPORTS == (
        "tcp",
    )
