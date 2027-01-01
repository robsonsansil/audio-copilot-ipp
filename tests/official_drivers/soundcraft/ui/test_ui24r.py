"""
Audio Copilot

Official Driver Plugin
Soundcraft

UI24R Tests.
"""

from src.official_drivers.soundcraft.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.soundcraft.ui.ui24r import UI24R


def create_console() -> ConsoleInfo:
    """
    Cria uma ConsoleInfo para utilização nos testes.
    """
    return ConsoleInfo(
        manufacturer="Soundcraft",
        family="UI",
        model="UI24R",
        serial_number="123456789",
        firmware_version="1.0.0",
    )


def test_create_ui24r() -> None:
    """
    Deve criar corretamente uma UI24R.
    """
    console = create_console()

    ui = UI24R(console_info=console)

    assert ui.console_info is console
    assert ui.connected is False


def test_family_property() -> None:
    """
    Deve retornar a família da console.
    """
    ui = UI24R(console_info=create_console())

    assert ui.family == "UI"


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """
    ui = UI24R(console_info=create_console())

    assert ui.model == "UI24R"


def test_manufacturer_property() -> None:
    """
    Deve retornar o fabricante.
    """
    ui = UI24R(console_info=create_console())

    assert ui.manufacturer == "Soundcraft"


def test_channels_property() -> None:
    """
    Deve retornar 24 canais.
    """
    ui = UI24R(console_info=create_console())

    assert ui.channels == 24


def test_identifier_property() -> None:
    """
    Deve retornar o identificador da console.
    """
    ui = UI24R(console_info=create_console())

    assert ui.identifier == "Soundcraft UI UI24R"


def test_connect() -> None:
    """
    Deve conectar a console.
    """
    ui = UI24R(console_info=create_console())

    ui.connect()

    assert ui.connected is True


def test_disconnect() -> None:
    """
    Deve desconectar a console.
    """
    ui = UI24R(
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

    ui = UI24R(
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
    ui = UI24R(console_info=create_console())

    representation = repr(ui)

    assert "UI24R" in representation
    assert "Soundcraft UI UI24R" in representation
    assert "connected=False" in representation
