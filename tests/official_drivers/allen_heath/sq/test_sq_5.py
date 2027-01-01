"""
Testes da console Allen & Heath SQ-5.
"""

from src.official_drivers.allen_heath.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.allen_heath.sq.sq_5 import (
    SQ5,
)


def test_should_create_console() -> None:
    """
    Deve criar a console SQ-5.
    """

    console = SQ5()

    assert isinstance(console.console, ConsoleInfo)
    assert console.model == "SQ-5"
    assert console.family == "SQ Series"
    assert console.manufacturer == "Allen & Heath"
    assert console.protocol == "SQ"
    assert console.firmware == "1.0.0"


def test_should_return_input_channels() -> None:
    """
    Deve retornar a quantidade de canais de entrada.
    """

    console = SQ5()

    assert console.input_channels() == 48


def test_should_return_output_channels() -> None:
    """
    Deve retornar a quantidade de canais de saída.
    """

    console = SQ5()

    assert console.output_channels() == 36


def test_should_support_touchscreen() -> None:
    """
    Deve indicar suporte à tela touchscreen.
    """

    console = SQ5()

    assert console.supports_touchscreen() is True


def test_should_return_console_identifier() -> None:
    """
    Deve retornar o identificador da console.
    """

    console = SQ5()

    assert (
        console.identifier()
        == "Allen & Heath SQ Series SQ-5"
    )


def test_should_support_its_model() -> None:
    """
    Deve reconhecer o próprio modelo.
    """

    console = SQ5()

    assert console.supports_model("SQ-5") is True
    assert console.supports_model("SQ-6") is False


def test_should_have_expected_repr() -> None:
    """
    Deve gerar a representação textual esperada.
    """

    console = SQ5()

    assert repr(console) == (
        "SQ5("
        "model='SQ-5', "
        "inputs=48, "
        "outputs=36)"
    )

