"""
Audio Copilot

Official Driver Plugin
Soundcraft

Vi5000 Tests.
"""

from src.official_drivers.soundcraft.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.soundcraft.vi.vi5000 import Vi5000


def create_console() -> ConsoleInfo:
    """
    Cria uma ConsoleInfo para utilização nos testes.
    """
    return ConsoleInfo(
        manufacturer="Soundcraft",
        family="Vi",
        model="Vi5000",
        serial_number="123456789",
        firmware_version="1.0.0",
    )


def test_create_vi5000() -> None:
    """
    Deve criar corretamente uma Vi5000.
    """
    console = create_console()

    vi = Vi5000(console_info=console)

    assert vi.console_info is console
    assert vi.connected is False


def test_family_property() -> None:
    """
    Deve retornar a família da console.
    """
    vi = Vi5000(console_info=create_console())

    assert vi.family == "Vi"


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """
    vi = Vi5000(console_info=create_console())

    assert vi.model == "Vi5000"


def test_manufacturer_property() -> None:
    """
    Deve retornar o fabricante.
    """
    vi = Vi5000(console_info=create_console())

    assert vi.manufacturer == "Soundcraft"


def test_channels_property() -> None:
    """
    Deve retornar 128 canais.
    """
    vi = Vi5000(console_info=create_console())

    assert vi.channels == 128


def test_identifier_property() -> None:
    """
    Deve retornar o identificador da console.
    """
    vi = Vi5000(console_info=create_console())

    assert vi.identifier == "Soundcraft Vi Vi5000"


def test_connect() -> None:
    """
    Deve conectar a console.
    """
    vi = Vi5000(console_info=create_console())

    vi.connect()

    assert vi.connected is True


def test_disconnect() -> None:
    """
    Deve desconectar a console.
    """
    vi = Vi5000(
        console_info=create_console(),
        connected=True,
    )

    vi.disconnect()

    assert vi.connected is False


def test_reset() -> None:
    """
    Deve reiniciar completamente a console.
    """
    console = create_console()

    vi = Vi5000(
        console_info=console,
        connected=True,
    )

    vi.reset()

    assert vi.connected is False
    assert console.serial_number == ""
    assert console.firmware_version == ""


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """
    vi = Vi5000(console_info=create_console())

    representation = repr(vi)

    assert "Vi5000" in representation
    assert "Soundcraft Vi Vi5000" in representation
    assert "connected=False" in representation
