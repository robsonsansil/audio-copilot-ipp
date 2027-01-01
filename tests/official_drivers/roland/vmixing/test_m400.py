"""
Audio Copilot

Official Driver Plugin
Roland

Tests for M-400 console.
"""

from src.official_drivers.roland.vmixing.m400 import (
    M400,
)


def test_should_create_m400() -> None:
    """
    Deve criar uma instÃ¢ncia da M-400.
    """

    console = M400()

    assert isinstance(console, M400)


def test_should_return_manufacturer() -> None:
    """
    Deve retornar o fabricante corretamente.
    """

    console = M400()

    assert console.manufacturer == "Roland"


def test_should_return_family() -> None:
    """
    Deve retornar a famÃ­lia corretamente.
    """

    console = M400()

    assert console.family_name() == "V-Mixing Series"


def test_should_return_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = M400()

    assert console.model_name() == "M-400"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = M400()

    assert console.supports_model() is True


def test_should_not_support_remote_control_initially() -> None:
    """
    Deve indicar que o controle remoto ainda não Ã© suportado.
    """

    console = M400()

    assert console.supports_remote_control() is False


def test_should_not_support_usb_recording_initially() -> None:
    """
    Deve indicar que a Gravação USB ainda não Ã© suportada.
    """

    console = M400()

    assert console.supports_usb_recording() is False


def test_should_return_repr() -> None:
    """
    Deve retornar a representaÃ§Ã£o textual corretamente.
    """

    console = M400()

    assert repr(console) == (
        "M400("
        "manufacturer='Roland', "
        "family='V-Mixing Series', "
        "model='M-400')"
    )

