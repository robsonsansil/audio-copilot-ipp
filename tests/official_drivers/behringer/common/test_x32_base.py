"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for X32 base model.
"""

from src.official_drivers.behringer.common.x32_base import (
    BehringerX32Base,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def create_console() -> ConsoleInfo:
    """
    Cria uma console utilizada pelos testes.
    """

    return ConsoleInfo(
        model="X32",
        ip_address="192.168.1.100",
        firmware="4.10",
        online=True,
    )


def test_default_attributes() -> None:
    """
    Deve inicializar corretamente os atributos padrão.
    """

    console = create_console()

    base = BehringerX32Base(console=console)

    assert base.console is console
    assert base.manufacturer == "Behringer"
    assert base.family == "X32"


def test_supports_model_returns_true_for_same_model() -> None:
    """
    Deve retornar True para o modelo correspondente.
    """

    base = BehringerX32Base(console=create_console())

    assert base.supports_model("X32") is True


def test_supports_model_returns_false_for_other_model() -> None:
    """
    Deve retornar False para modelos diferentes.
    """

    base = BehringerX32Base(console=create_console())

    assert base.supports_model("X32 Rack") is False


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """

    base = BehringerX32Base(console=create_console())

    assert base.model == "X32"


def test_ip_address_property() -> None:
    """
    Deve retornar o endereço IP da console.
    """

    base = BehringerX32Base(console=create_console())

    assert base.ip_address == "192.168.1.100"


def test_firmware_property() -> None:
    """
    Deve retornar a versão do firmware.
    """

    base = BehringerX32Base(console=create_console())

    assert base.firmware == "4.10"


def test_online_property() -> None:
    """
    Deve retornar o estado online da console.
    """

    base = BehringerX32Base(console=create_console())

    assert base.online is True


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    base = BehringerX32Base(console=create_console())

    representation = repr(base)

    assert "BehringerX32Base" in representation
    assert "model='X32'" in representation
    assert "ip='192.168.1.100'" in representation
    assert "online=True" in representation
