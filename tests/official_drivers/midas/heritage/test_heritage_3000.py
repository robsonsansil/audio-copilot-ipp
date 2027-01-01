"""
Audio Copilot

Official Driver Plugin
Midas

Heritage 3000 console tests.
"""

from src.official_drivers.midas.heritage.heritage_3000 import (
    Heritage3000,
)
from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


def create_console(
    **kwargs,
) -> Heritage3000:
    """
    Cria uma console Heritage 3000 para testes.
    """

    info = {
        "manufacturer": "Midas",
        "family": "Heritage",
        "model": "Heritage 3000",
        "firmware": "2.10",
        "serial_number": "H3000123456",
        "ip_address": "192.168.0.30",
        "online": True,
    }

    info.update(kwargs)

    return Heritage3000(
        console=ConsoleInfo(**info),
    )


def test_product_name() -> None:
    """
    Deve retornar o nome comercial da console.
    """

    console = create_console()

    assert console.product_name() == "Heritage 3000"


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    console = create_console()

    assert console.manufacturer() == "Midas"


def test_model() -> None:
    """
    Deve retornar o modelo.
    """

    console = create_console()

    assert console.model() == "Heritage 3000"


def test_firmware() -> None:
    """
    Deve retornar a versão do firmware.
    """

    console = create_console()

    assert console.firmware() == "2.10"


def test_serial_number() -> None:
    """
    Deve retornar o número de série.
    """

    console = create_console()

    assert console.serial_number() == "H3000123456"


def test_endpoint() -> None:
    """
    Deve retornar o endpoint da console.
    """

    console = create_console()

    assert console.endpoint() == "192.168.0.30"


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


def test_supports_automation() -> None:
    """
    Deve indicar que a console não suporta automação.
    """

    console = create_console()

    assert console.supports_automation() is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    console = create_console()

    representation = repr(console)

    assert "Heritage3000" in representation
    assert "model='Heritage 3000'" in representation
    assert "ip='192.168.0.30'" in representation
    assert "online=True" in representation
