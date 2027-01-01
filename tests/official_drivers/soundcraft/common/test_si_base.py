"""
Audio Copilot

Official Driver Plugin
Soundcraft

SI Base Tests.
"""

from src.official_drivers.soundcraft.common.si_base import (
    SIBase,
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
        family="Si",
        model="Si Impact",
        serial_number="123456",
        firmware_version="1.0.0",
    )


def test_create_si_base() -> None:
    """
    Deve criar corretamente uma instância de SIBase.
    """
    console = create_console()

    si = SIBase(console_info=console)

    assert si.console_info is console
    assert si.connected is False


def test_family_property() -> None:
    """
    Deve retornar a família da console.
    """
    si = SIBase(console_info=create_console())

    assert si.family == "Si"


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """
    si = SIBase(console_info=create_console())

    assert si.model == "Si Impact"


def test_manufacturer_property() -> None:
    """
    Deve retornar o fabricante da console.
    """
    si = SIBase(console_info=create_console())

    assert si.manufacturer == "Soundcraft"


def test_connect() -> None:
    """
    Deve marcar a console como conectada.
    """
    si = SIBase(console_info=create_console())

    si.connect()

    assert si.connected is True


def test_disconnect() -> None:
    """
    Deve marcar a console como desconectada.
    """
    si = SIBase(
        console_info=create_console(),
        connected=True,
    )

    si.disconnect()

    assert si.connected is False


def test_reset() -> None:
    """
    Deve reiniciar completamente a console.
    """
    console = create_console()

    si = SIBase(
        console_info=console,
        connected=True,
    )

    si.reset()

    assert si.connected is False
    assert console.serial_number == ""
    assert console.firmware_version == ""


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """
    si = SIBase(console_info=create_console())

    representation = repr(si)

    assert "SIBase" in representation
    assert "Si Impact" in representation
    assert "connected=False" in representation
