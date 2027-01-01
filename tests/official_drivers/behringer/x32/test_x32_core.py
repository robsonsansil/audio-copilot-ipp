"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Behringer X32 Core.
"""

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.behringer.x32.x32_core import (
    BehringerX32Core,
)


def create_console(
    model: str = "X32 Core",
) -> ConsoleInfo:
    """
    Cria uma console para utilização nos testes.
    """

    return ConsoleInfo(
        model=model,
        ip_address="192.168.1.104",
        firmware="4.10",
        online=True,
    )


def test_constructor() -> None:
    """
    Deve criar a instância corretamente.
    """

    console = create_console()

    core = BehringerX32Core(console)

    assert core.console is console
    assert core.manufacturer == "Behringer"
    assert core.family == "X32"


def test_product_name() -> None:
    """
    Deve retornar o nome comercial.
    """

    core = BehringerX32Core(create_console())

    assert core.product_name == "Behringer X32 Core"


def test_model_code() -> None:
    """
    Deve retornar o código do modelo.
    """

    core = BehringerX32Core(create_console())

    assert core.model_code == "X32 Core"


def test_is_compatible_returns_true() -> None:
    """
    Deve reconhecer uma console X32 Core.
    """

    core = BehringerX32Core(
        create_console("X32 Core")
    )

    assert core.is_compatible() is True


def test_is_compatible_returns_false() -> None:
    """
    Não deve reconhecer outro modelo.
    """

    core = BehringerX32Core(
        create_console("X32 Rack")
    )

    assert core.is_compatible() is False


def test_inherited_properties() -> None:
    """
    Deve expor corretamente as propriedades herdadas.
    """

    core = BehringerX32Core(create_console())

    assert core.model == "X32 Core"
    assert core.ip_address == "192.168.1.104"
    assert core.firmware == "4.10"
    assert core.online is True


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    core = BehringerX32Core(create_console())

    representation = repr(core)

    assert "BehringerX32Core" in representation
    assert "model='X32 Core'" in representation
    assert "ip='192.168.1.104'" in representation
    assert "online=True" in representation
