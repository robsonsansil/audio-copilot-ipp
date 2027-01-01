"""
Audio Copilot

Official Driver Plugin
Midas

M32 base class tests.
"""

from src.official_drivers.midas.common.m32_base import (
    M32Base,
)
from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


def create_console(
    **kwargs,
) -> M32Base:
    """
    Cria uma console M32 Base para testes.
    """

    info = {
        "manufacturer": "Midas",
        "family": "M32",
        "model": "M32",
        "firmware": "4.09",
        "serial_number": "MIDAS123456",
        "ip_address": "192.168.0.10",
        "mac_address": "00:11:22:33:44:55",
        "online": True,
    }

    info.update(kwargs)

    return M32Base(
        console=ConsoleInfo(**info),
    )


def test_model() -> None:
    """
    Deve retornar o modelo da console.
    """

    console = create_console()

    assert console.model() == "M32"


def test_family() -> None:
    """
    Deve retornar a família da console.
    """

    console = create_console()

    assert console.family() == "M32"


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    console = create_console()

    assert console.manufacturer() == "Midas"


def test_firmware() -> None:
    """
    Deve retornar a versão do firmware.
    """

    console = create_console()

    assert console.firmware() == "4.09"


def test_serial_number() -> None:
    """
    Deve retornar o número de série.
    """

    console = create_console()

    assert console.serial_number() == "MIDAS123456"


def test_endpoint() -> None:
    """
    Deve retornar o endpoint da console.
    """

    console = create_console()

    assert console.endpoint() == "192.168.0.10"


def test_is_online() -> None:
    """
    Deve indicar que a console está online.
    """

    console = create_console()

    assert console.is_online() is True


def test_is_offline() -> None:
    """
    Deve indicar que a console está offline.
    """

    console = create_console(
        online=False,
    )

    assert console.is_online() is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    console = create_console()

    representation = repr(console)

    assert "M32Base" in representation
    assert "model='M32'" in representation
    assert "ip='192.168.0.10'" in representation
    assert "online=True" in representation
