"""
Audio Copilot

Official Driver Plugin
Roland

Tests for M-480 console.
"""

from src.official_drivers.roland.vmixing.m480 import (
    M480,
)


def test_should_create_m480() -> None:
    """
    Deve criar uma instÃ¢ncia da M-480.
    """

    console = M480()

    assert isinstance(console, M480)


def test_should_return_manufacturer() -> None:
    """
    Deve retornar o fabricante corretamente.
    """

    console = M480()

    assert console.manufacturer == "Roland"


def test_should_return_family() -> None:
    """
    Deve retornar a famÃ­lia corretamente.
    """

    console = M480()

    assert console.family_name() == "V-Mixing Series"


def test_should_return_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = M480()

    assert console.model_name() == "M-480"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = M480()

    assert console.supports_model() is True


def test_should_not_support_remote_control_initially() -> None:
    """
    Deve indicar que o controle remoto ainda não Ã© suportado.
    """

    console = M480()

    assert console.supports_remote_control() is False


def test_should_not_support_usb_recording_initially() -> None:
    """
    Deve indicar que a Gravação USB ainda não Ã© suportada.
    """

    console = M480()

    assert console.supports_usb_recording() is False


def test_should_return_repr() -> None:
    """
    Deve retornar a representaÃ§Ã£o textual corretamente.
    """

    console = M480()

    assert repr(console) == (
        "M480("
        "manufacturer='Roland', "
        "family='V-Mixing Series', "
        "model='M-480')"
    )

