"""
Tests

Official Driver Plugin
Yamaha

Exceptions.
"""

import pytest

from src.official_drivers.yamaha.exceptions import (
    YamahaAuthenticationError,
    YamahaConnectionError,
    YamahaDiscoveryError,
    YamahaError,
    YamahaProtocolError,
    YamahaTimeoutError,
    YamahaTransportError,
)


def test_should_create_base_exception() -> None:
    """
    Deve criar a exceção base.
    """

    exception = YamahaError("erro")

    assert isinstance(exception, YamahaError)
    assert str(exception) == "erro"


def test_should_create_connection_exception() -> None:
    """
    Deve criar uma exceção de conexão.
    """

    exception = YamahaConnectionError("erro")

    assert isinstance(exception, YamahaConnectionError)
    assert isinstance(exception, YamahaError)
    assert str(exception) == "erro"


def test_should_create_protocol_exception() -> None:
    """
    Deve criar uma exceção de protocolo.
    """

    exception = YamahaProtocolError("erro")

    assert isinstance(exception, YamahaProtocolError)
    assert isinstance(exception, YamahaError)
    assert str(exception) == "erro"


def test_should_create_discovery_exception() -> None:
    """
    Deve criar uma exceção de descoberta.
    """

    exception = YamahaDiscoveryError("erro")

    assert isinstance(exception, YamahaDiscoveryError)
    assert isinstance(exception, YamahaError)
    assert str(exception) == "erro"


def test_should_create_authentication_exception() -> None:
    """
    Deve criar uma exceção de autenticação.
    """

    exception = YamahaAuthenticationError("erro")

    assert isinstance(exception, YamahaAuthenticationError)
    assert isinstance(exception, YamahaError)
    assert str(exception) == "erro"


def test_should_create_timeout_exception() -> None:
    """
    Deve criar uma exceção de timeout.
    """

    exception = YamahaTimeoutError("erro")

    assert isinstance(exception, YamahaTimeoutError)
    assert isinstance(exception, YamahaError)
    assert str(exception) == "erro"


def test_should_create_transport_exception() -> None:
    """
    Deve criar uma exceção de transporte.
    """

    exception = YamahaTransportError("erro")

    assert isinstance(exception, YamahaTransportError)
    assert isinstance(exception, YamahaError)
    assert str(exception) == "erro"


def test_should_raise_connection_exception() -> None:
    """
    Deve lançar uma exceção de conexão.
    """

    with pytest.raises(YamahaConnectionError):
        raise YamahaConnectionError("connection failed")


def test_should_raise_protocol_exception() -> None:
    """
    Deve lançar uma exceção de protocolo.
    """

    with pytest.raises(YamahaProtocolError):
        raise YamahaProtocolError("protocol failed")


def test_should_raise_discovery_exception() -> None:
    """
    Deve lançar uma exceção de descoberta.
    """

    with pytest.raises(YamahaDiscoveryError):
        raise YamahaDiscoveryError("discovery failed")


def test_should_raise_authentication_exception() -> None:
    """
    Deve lançar uma exceção de autenticação.
    """

    with pytest.raises(YamahaAuthenticationError):
        raise YamahaAuthenticationError("authentication failed")


def test_should_raise_timeout_exception() -> None:
    """
    Deve lançar uma exceção de timeout.
    """

    with pytest.raises(YamahaTimeoutError):
        raise YamahaTimeoutError("timeout")


def test_should_raise_transport_exception() -> None:
    """
    Deve lançar uma exceção de transporte.
    """

    with pytest.raises(YamahaTransportError):
        raise YamahaTransportError("transport failed")

