"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Behringer X32 Rack.
"""

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.behringer.x32.x32_rack import (
    BehringerX32Rack,
)


def create_console(
    model: str = "X32 Rack",
) -> ConsoleInfo:
    """
    Cria uma console para utilização nos testes.
    """

    return ConsoleInfo(
        model=model,
        ip_address="192.168.1.103",
        firmware="4.10",
        online=True,
    )


def test_constructor() -> None:
    """
    Deve criar a instância corretamente.
    """

    console = create_console()

    rack = BehringerX32Rack(console)

    assert rack.console is console
    assert rack.manufacturer == "Behringer"
    assert rack.family == "X32"


def test_product_name() -> None:
    """
    Deve retornar o nome comercial.
    """

    rack = BehringerX32Rack(create_console())

    assert rack.product_name == "Behringer X32 Rack"


def test_model_code() -> None:
    """
    Deve retornar o código do modelo.
    """

    rack = BehringerX32Rack(create_console())

    assert rack.model_code == "X32 Rack"


def test_is_compatible_returns_true() -> None:
    """
    Deve reconhecer uma console X32 Rack.
    """

    rack = BehringerX32Rack(
        create_console("X32 Rack")
    )

    assert rack.is_compatible() is True


def test_is_compatible_returns_false() -> None:
    """
    Não deve reconhecer outro modelo.
    """

    rack = BehringerX32Rack(
        create_console("X32 Producer")
    )

    assert rack.is_compatible() is False


def test_inherited_properties() -> None:
    """
    Deve expor corretamente as propriedades herdadas.
    """

    rack = BehringerX32Rack(create_console())

    assert rack.model == "X32 Rack"
    assert rack.ip_address == "192.168.1.103"
    assert rack.firmware == "4.10"
    assert rack.online is True


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    rack = BehringerX32Rack(create_console())

    representation = repr(rack)

    assert "BehringerX32Rack" in representation
    assert "model='X32 Rack'" in representation
    assert "ip='192.168.1.103'" in representation
    assert "online=True" in representation
