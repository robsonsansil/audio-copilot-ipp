"""
Audio Copilot

Official Driver Plugin
Soundcraft

SI Compact Tests.
"""

from src.official_drivers.soundcraft.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.soundcraft.si.si_compact import (
    SICompact,
)


def create_console() -> ConsoleInfo:
    """
    Cria uma ConsoleInfo para utilização nos testes.
    """
    return ConsoleInfo(
        manufacturer="Soundcraft",
        family="Si",
        model="Si Compact",
        serial_number="123456789",
        firmware_version="1.0.0",
    )


def test_create_si_compact() -> None:
    """
    Deve criar corretamente uma SICompact.
    """
    console = create_console()

    si = SICompact(console_info=console)

    assert si.console_info is console
    assert si.connected is False


def test_family_property() -> None:
    """
    Deve retornar a família da console.
    """
    si = SICompact(console_info=create_console())

    assert si.family == "Si"


def test_model_property() -> None:
    """
    Deve retornar o modelo da console.
    """
    si = SICompact(console_info=create_console())

    assert si.model == "Si Compact"


def test_manufacturer_property() -> None:
    """
    Deve retornar o fabricante.
    """
    si = SICompact(console_info=create_console())

    assert si.manufacturer == "Soundcraft"


def test_channels_property() -> None:
    """
    Deve retornar 40 canais.
    """
    si = SICompact(console_info=create_console())

    assert si.channels == 40


def test_identifier_property() -> None:
    """
    Deve retornar o identificador da console.
    """
    si = SICompact(console_info=create_console())

    assert si.identifier == "Soundcraft Si Si Compact"


def test_connect() -> None:
    """
    Deve conectar a console.
    """
    si = SICompact(console_info=create_console())

    si.connect()

    assert si.connected is True


def test_disconnect() -> None:
    """
    Deve desconectar a console.
    """
    si = SICompact(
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

    si = SICompact(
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
    si = SICompact(console_info=create_console())

    representation = repr(si)

    assert "SICompact" in representation
    assert "Soundcraft Si Si Compact" in representation
    assert "connected=False" in representation
