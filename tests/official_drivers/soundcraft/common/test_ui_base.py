"""
Audio Copilot

Official Driver Plugin
Soundcraft

UI Base Tests.
"""

from src.official_drivers.soundcraft.common.ui_base import (
    UIBase,
)
from src.official_drivers.soundcraft.models.console_info import (
    ConsoleInfo,
)


def create_console() -> ConsoleInfo:
    """
    Cria uma ConsoleInfo para utilização nos testes.
    """
    return ConsoleInfo(
        manufacturer="Soundcraft",
        family="UI",
        model="UI24R",
        serial_number="123456",
        firmware_version="1.0.0",
    )


def test_create_ui_base() -> None:
    """
    Deve criar corretamente uma instância de UIBase.
    """
    console = create_console()

    ui = UIBase(console_info=console)

    assert ui.console_info is console
    assert ui.connected is False


def test_family_property() -> None:
    """
    Deve retornar a família da console.
    """
    ui = UIBase(console_info=create_console())

    assert ui.family == "UI"


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """
    ui = UIBase(console_info=create_console())

    assert ui.model == "UI24R"


def test_manufacturer_property() -> None:
    """
    Deve retornar o fabricante da console.
    """
    ui = UIBase(console_info=create_console())

    assert ui.manufacturer == "Soundcraft"


def test_connect() -> None:
    """
    Deve marcar a console como conectada.
    """
    ui = UIBase(console_info=create_console())

    ui.connect()

    assert ui.connected is True


def test_disconnect() -> None:
    """
    Deve marcar a console como desconectada.
    """
    ui = UIBase(
        console_info=create_console(),
        connected=True,
    )

    ui.disconnect()

    assert ui.connected is False


def test_reset() -> None:
    """
    Deve reiniciar completamente a console.
    """
    console = create_console()

    ui = UIBase(
        console_info=console,
        connected=True,
    )

    ui.reset()

    assert ui.connected is False
    assert console.serial_number == ""
    assert console.firmware_version == ""


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """
    ui = UIBase(console_info=create_console())

    representation = repr(ui)

    assert "UIBase" in representation
    assert "UI24R" in representation
    assert "connected=False" in representation
