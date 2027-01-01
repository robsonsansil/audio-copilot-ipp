"""
Testes da console Allen & Heath SQ-7.
"""

from src.official_drivers.allen_heath.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.allen_heath.sq.sq_7 import (
    SQ7,
)


def test_should_create_console() -> None:
    """
    Deve criar a console SQ-7.
    """

    console = SQ7()

    assert isinstance(console.console, ConsoleInfo)
    assert console.model == "SQ-7"
    assert console.family == "SQ Series"
    assert console.manufacturer == "Allen & Heath"
    assert console.protocol == "SQ"
    assert console.firmware == "1.0.0"
    assert console.description == "Allen & Heath SQ-7"


def test_should_return_input_channels() -> None:
    """
    Deve retornar a quantidade de canais de entrada.
    """

    console = SQ7()

    assert console.input_channels() == 48


def test_should_return_output_channels() -> None:
    """
    Deve retornar a quantidade de canais de saída.
    """

    console = SQ7()

    assert console.output_channels() == 36


def test_should_support_touchscreen() -> None:
    """
    Deve indicar suporte à tela touchscreen.
    """

    console = SQ7()

    assert console.supports_touchscreen() is True


def test_should_return_console_identifier() -> None:
    """
    Deve retornar o identificador da console.
    """

    console = SQ7()

    assert (
        console.identifier()
        == "Allen & Heath SQ Series SQ-7"
    )


def test_should_support_its_model() -> None:
    """
    Deve reconhecer o próprio modelo.
    """

    console = SQ7()

    assert console.supports_model("SQ-7") is True
    assert console.supports_model("SQ-5") is False


def test_should_have_expected_repr() -> None:
    """
    Deve gerar a representação textual esperada.
    """

    console = SQ7()

    assert repr(console) == (
        "SQ7("
        "model='SQ-7', "
        "inputs=48, "
        "outputs=36)"
    )

