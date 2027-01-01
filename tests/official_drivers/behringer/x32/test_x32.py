"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Behringer X32.
"""

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.behringer.x32.x32 import (
    BehringerX32,
)


def create_console(
    model: str = "X32",
) -> ConsoleInfo:
    """
    Cria uma console para utilização nos testes.
    """

    return ConsoleInfo(
        model=model,
        ip_address="192.168.1.100",
        firmware="4.10",
        online=True,
    )


def test_constructor() -> None:
    """
    Deve criar a instância corretamente.
    """

    console = create_console()

    x32 = BehringerX32(console)

    assert x32.console is console
    assert x32.manufacturer == "Behringer"
    assert x32.family == "X32"


def test_product_name() -> None:
    """
    Deve retornar o nome comercial.
    """

    x32 = BehringerX32(create_console())

    assert x32.product_name == "Behringer X32"


def test_model_code() -> None:
    """
    Deve retornar o código do modelo.
    """

    x32 = BehringerX32(create_console())

    assert x32.model_code == "X32"


def test_is_compatible_returns_true() -> None:
    """
    Deve reconhecer uma console X32.
    """

    x32 = BehringerX32(create_console("X32"))

    assert x32.is_compatible() is True


def test_is_compatible_returns_false() -> None:
    """
    Não deve reconhecer outro modelo.
    """

    x32 = BehringerX32(create_console("X32 Rack"))

    assert x32.is_compatible() is False


def test_inherited_properties() -> None:
    """
    Deve expor as propriedades herdadas da classe base.
    """

    x32 = BehringerX32(create_console())

    assert x32.model == "X32"
    assert x32.ip_address == "192.168.1.100"
    assert x32.firmware == "4.10"
    assert x32.online is True


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    x32 = BehringerX32(create_console())

    representation = repr(x32)

    assert "BehringerX32" in representation
    assert "model='X32'" in representation
    assert "ip='192.168.1.100'" in representation
    assert "online=True" in representation
