"""
Audio Copilot

Official Driver
Allen & Heath

Tests for Broadcast.
"""

from src.official_drivers.allen_heath.discovery.broadcast import (
    Broadcast,
)


def test_instance() -> None:
    """
    Deve instanciar o Broadcast.
    """

    broadcast = Broadcast()

    assert isinstance(
        broadcast,
        Broadcast,
    )


def test_default_host() -> None:
    """
    Deve utilizar o endereço de broadcast padrão.
    """

    broadcast = Broadcast()

    assert (
        broadcast.host
        == "255.255.255.255"
    )


def test_default_port() -> None:
    """
    Deve utilizar a porta padrão.
    """

    broadcast = Broadcast()

    assert (
        broadcast.port
        == 51325
    )


def test_address() -> None:
    """
    Deve retornar o endereço de broadcast.
    """

    broadcast = Broadcast()

    assert broadcast.address == (
        "255.255.255.255",
        51325,
    )


def test_custom_values() -> None:
    """
    Deve permitir informar host e porta.
    """

    broadcast = Broadcast(
        host="192.168.0.255",
        port=60000,
    )

    assert broadcast.host == "192.168.0.255"

    assert broadcast.port == 60000

    assert broadcast.address == (
        "192.168.0.255",
        60000,
    )


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    broadcast = Broadcast()

    representation = repr(
        broadcast,
    )

    assert "Broadcast" in representation
