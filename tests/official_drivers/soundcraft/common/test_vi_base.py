"""
Audio Copilot

Official Driver Plugin
Soundcraft

Vi Base Tests.
"""

from src.official_drivers.soundcraft.common.vi_base import (
    ViBase,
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
        family="Vi",
        model="Vi3000",
        serial_number="123456",
        firmware_version="1.0.0",
    )


def test_create_vi_base() -> None:
    """
    Deve criar corretamente uma instância de ViBase.
    """
    console = create_console()

    vi = ViBase(console_info=console)

    assert vi.console_info is console
    assert vi.connected is False


def test_family_property() -> None:
    """
    Deve retornar a família da console.
    """
    vi = ViBase(console_info=create_console())

    assert vi.family == "Vi"


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """
    vi = ViBase(console_info=create_console())

    assert vi.model == "Vi3000"


def test_manufacturer_property() -> None:
    """
    Deve retornar o fabricante da console.
    """
    vi = ViBase(console_info=create_console())

    assert vi.manufacturer == "Soundcraft"


def test_connect() -> None:
    """
    Deve marcar a console como conectada.
    """
    vi = ViBase(console_info=create_console())

    vi.connect()

    assert vi.connected is True


def test_disconnect() -> None:
    """
    Deve marcar a console como desconectada.
    """
    vi = ViBase(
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

    vi = ViBase(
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
    vi = ViBase(console_info=create_console())

    representation = repr(vi)

    assert "ViBase" in representation
    assert "Vi3000" in representation
    assert "connected=False" in representation
