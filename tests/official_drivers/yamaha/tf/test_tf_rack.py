"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for TF-Rack console.
"""

from src.official_drivers.yamaha.tf.tf_rack import (
    TFRack,
)


def test_should_create_tf_rack() -> None:
    """
    Deve criar uma instÃ¢ncia da TF-Rack.
    """

    console = TFRack()

    assert console is not None


def test_should_return_correct_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    console = TFRack()

    assert console.manufacturer == "Yamaha"


def test_should_return_correct_family() -> None:
    """
    Deve retornar a famÃ­lia correta.
    """

    console = TFRack()

    assert console.family == "TF Series"
    assert console.family_name() == "TF Series"


def test_should_return_correct_model() -> None:
    """
    Deve retornar o modelo correto.
    """

    console = TFRack()

    assert console.model == "TF-Rack"
    assert console.model_name() == "TF-Rack"


def test_should_support_model() -> None:
    """
    Deve indicar que o modelo Ã© suportado.
    """

    console = TFRack()

    assert console.supports_model() is True


def test_should_not_support_dante_initially() -> None:
    """
    Inicialmente não deve suportar Dante.
    """

    console = TFRack()

    assert console.supports_dante() is False


def test_should_not_support_remote_control_initially() -> None:
    """
    Inicialmente não deve suportar controle remoto.
    """

    console = TFRack()

    assert console.supports_remote_control() is False


def test_repr_should_contain_main_information() -> None:
    """
    __repr__ deve conter as principais informaÃ§Ãµes.
    """

    console = TFRack()

    representation = repr(console)

    assert "TF-Rack" in representation
    assert "Yamaha" in representation
    assert "TF Series" in representation

