"""
Tests for Behringer discovery broadcast.
"""

from src.official_drivers.behringer.discovery.broadcast import (
    BehringerBroadcast,
)


def test_default_values():
    """Valida os valores padrão."""

    broadcast = BehringerBroadcast()

    assert broadcast.address == "255.255.255.255"
    assert broadcast.port == 10023
    assert broadcast.message == b"/xinfo"
    assert broadcast.enabled is True


def test_build_packet():
    """Valida o pacote de broadcast."""

    broadcast = BehringerBroadcast()

    assert broadcast.build_packet() == b"/xinfo"


def test_build_packet_custom_message():
    """Valida pacote personalizado."""

    message = b"/custom"

    broadcast = BehringerBroadcast(message=message)

    assert broadcast.build_packet() == message


def test_disable():
    """Deve desabilitar o broadcast."""

    broadcast = BehringerBroadcast()

    broadcast.disable()

    assert broadcast.enabled is False
    assert broadcast.is_enabled() is False


def test_enable():
    """Deve habilitar o broadcast."""

    broadcast = BehringerBroadcast(enabled=False)

    broadcast.enable()

    assert broadcast.enabled is True
    assert broadcast.is_enabled() is True


def test_disable_then_enable():
    """Deve permitir alternar entre habilitado e desabilitado."""

    broadcast = BehringerBroadcast()

    broadcast.disable()
    assert broadcast.is_enabled() is False

    broadcast.enable()
    assert broadcast.is_enabled() is True
