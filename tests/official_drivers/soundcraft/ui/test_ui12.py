"""
Audio Copilot

Official Driver Plugin
Soundcraft

UI12 Tests.
"""

from src.official_drivers.soundcraft.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.soundcraft.ui.ui12 import UI12


def create_console() -> ConsoleInfo:
    """
    Cria uma ConsoleInfo para utilização nos testes.
    """
    return ConsoleInfo(
        manufacturer="Soundcraft",
        family="UI",
        model="UI12",
        serial_number="123456789",
        firmware_version="1.0.0",
    )


def test_create_ui12() -> None:
    """
    Deve criar corretamente uma UI12.
    """
    console = create_console()

    ui = UI12(console_info=console)

    assert ui.console_info is console
    assert ui.connected is False


def test_family_property() -> None:
    """
    Deve retornar a família da console.
    """
    ui = UI12(console_info=create_console())

    assert ui.family == "UI"


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """
    ui = UI12(console_info=create_console())

    assert ui.model == "UI12"


def test_manufacturer_property() -> None:
    """
    Deve retornar o fabricante.
    """
    ui = UI12(console_info=create_console())

    assert ui.manufacturer == "Soundcraft"


def test_channels_property() -> None:
    """
    Deve retornar 12 canais.
    """
    ui = UI12(console_info=create_console())

    assert ui.channels == 12


def test_identifier_property() -> None:
    """
    Deve retornar o identificador da console.
    """
    ui = UI12(console_info=create_console())

    assert ui.identifier == "Soundcraft UI UI12"


def test_connect() -> None:
    """
    Deve conectar a console.
    """
    ui = UI12(console_info=create_console())

    ui.connect()

    assert ui.connected is True


def test_disconnect() -> None:
    """
    Deve desconectar a console.
    """
    ui = UI12(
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

    ui = UI12(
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
    ui = UI12(console_info=create_console())

    representation = repr(ui)

    assert "UI12" in representation
    assert "Soundcraft UI UI12" in representation
    assert "connected=False" in representation
