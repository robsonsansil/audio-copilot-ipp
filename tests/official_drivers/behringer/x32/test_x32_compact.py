"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Behringer X32 Compact.
"""

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.behringer.x32.x32_compact import (
    BehringerX32Compact,
)


def create_console(
    model: str = "X32 Compact",
) -> ConsoleInfo:
    """
    Cria uma console para utilização nos testes.
    """

    return ConsoleInfo(
        model=model,
        ip_address="192.168.1.101",
        firmware="4.10",
        online=True,
    )


def test_constructor() -> None:
    """
    Deve criar a instância corretamente.
    """

    console = create_console()

    compact = BehringerX32Compact(console)

    assert compact.console is console
    assert compact.manufacturer == "Behringer"
    assert compact.family == "X32"


def test_product_name() -> None:
    """
    Deve retornar o nome comercial.
    """

    compact = BehringerX32Compact(create_console())

    assert compact.product_name == "Behringer X32 Compact"


def test_model_code() -> None:
    """
    Deve retornar o código do modelo.
    """

    compact = BehringerX32Compact(create_console())

    assert compact.model_code == "X32 Compact"


def test_is_compatible_returns_true() -> None:
    """
    Deve reconhecer uma console X32 Compact.
    """

    compact = BehringerX32Compact(
        create_console("X32 Compact")
    )

    assert compact.is_compatible() is True


def test_is_compatible_returns_false() -> None:
    """
    Não deve reconhecer outro modelo.
    """

    compact = BehringerX32Compact(
        create_console("X32 Rack")
    )

    assert compact.is_compatible() is False


def test_inherited_properties() -> None:
    """
    Deve expor corretamente as propriedades herdadas.
    """

    compact = BehringerX32Compact(create_console())

    assert compact.model == "X32 Compact"
    assert compact.ip_address == "192.168.1.101"
    assert compact.firmware == "4.10"
    assert compact.online is True


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    compact = BehringerX32Compact(create_console())

    representation = repr(compact)

    assert "BehringerX32Compact" in representation
    assert "model='X32 Compact'" in representation
    assert "ip='192.168.1.101'" in representation
    assert "online=True" in representation
