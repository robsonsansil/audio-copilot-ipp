"""
Audio Copilot

Official Driver Plugin
Soundcraft

UI24 Tests.
"""

from src.official_drivers.soundcraft.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.soundcraft.ui.ui24 import UI24


def create_console() -> ConsoleInfo:
    """
    Cria uma ConsoleInfo para utilização nos testes.
    """
    return ConsoleInfo(
        manufacturer="Soundcraft",
        family="UI",
        model="UI24",
        serial_number="123456",
        firmware_version="1.0.0",
    )


def test_create_ui24() -> None:
    """
    Deve criar corretamente uma instância de UI24.
    """
    console = create_console()

    ui = UI24(console_info=console)

    assert ui.console_info is console
    assert ui.connected is False


def test_channels_property() -> None:
    """
    Deve retornar a quantidade correta de canais.
    """
    ui = UI24(console_info=create_console())

    assert ui.channels == 24


def test_identifier_property() -> None:
    """
    Deve retornar o identificador da console.
    """
    ui = UI24(console_info=create_console())

    assert (
        ui.identifier
        == "Soundcraft UI UI24"
    )


def test_connect() -> None:
    """
    Deve marcar a console como conectada.
    """
    ui = UI24(console_info=create_console())

    ui.connect()

    assert ui.connected is True


def test_disconnect() -> None:
    """
    Deve marcar a console como desconectada.
    """
    ui = UI24(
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

    ui = UI24(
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
    ui = UI24(console_info=create_console())

    representation = repr(ui)

    assert "UI24" in representation
    assert "Soundcraft UI UI24" in representation
    assert "connected=False" in representation
