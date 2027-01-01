"""
Tests for ConsoleInfo.
"""

from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


def create_console() -> ConsoleInfo:
    """
    Cria uma console para testes.
    """

    return ConsoleInfo(
        family="M32",
        model="M32R",
        serial_number="MID123456",
        firmware="1.0.0",
        ip_address="192.168.0.10",
        mac_address="00:11:22:33:44:55",
        online=False,
    )


def test_default_values() -> None:
    """
    Deve criar a console com os valores padrão.
    """

    console = ConsoleInfo()

    assert console.manufacturer == "Midas"
    assert console.family == ""
    assert console.model == ""
    assert console.serial_number == ""
    assert console.firmware == ""
    assert console.ip_address == ""
    assert console.mac_address == ""
    assert console.online is False


def test_endpoint() -> None:
    """
    Deve retornar o endereço IP da console.
    """

    console = create_console()

    assert console.endpoint() == "192.168.0.10"


def test_is_online_true() -> None:
    """
    Deve indicar quando a console está online.
    """

    console = create_console()
    console.online = True

    assert console.is_online() is True


def test_is_online_false() -> None:
    """
    Deve indicar quando a console está offline.
    """

    console = create_console()

    assert console.is_online() is False


def test_repr() -> None:
    """
    Deve gerar a representação textual da console.
    """

    console = create_console()

    representation = repr(console)

    assert "ConsoleInfo" in representation
    assert "M32R" in representation
    assert "192.168.0.10" in representation
    assert "online=False" in representation
