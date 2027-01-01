"""
Audio Copilot

Official Driver Plugin
Midas

Heritage-D console tests.
"""

from src.official_drivers.midas.heritage.heritage_d import (
    HeritageD,
)
from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


def create_console(
    **kwargs,
) -> HeritageD:
    """
    Cria uma console Heritage-D para testes.
    """

    info = {
        "manufacturer": "Midas",
        "family": "Heritage",
        "model": "Heritage-D",
        "firmware": "1.20",
        "serial_number": "HD123456789",
        "ip_address": "192.168.0.20",
        "online": True,
    }

    info.update(kwargs)

    return HeritageD(
        console=ConsoleInfo(**info),
    )


def test_product_name() -> None:
    """
    Deve retornar o nome comercial da console.
    """

    console = create_console()

    assert console.product_name() == "Heritage-D"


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

    assert console.model() == "Heritage-D"


def test_firmware() -> None:
    """
    Deve retornar a versão do firmware.
    """

    console = create_console()

    assert console.firmware() == "1.20"


def test_serial_number() -> None:
    """
    Deve retornar o número de série.
    """

    console = create_console()

    assert console.serial_number() == "HD123456789"


def test_endpoint() -> None:
    """
    Deve retornar o endpoint da console.
    """

    console = create_console()

    assert console.endpoint() == "192.168.0.20"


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
    Deve indicar suporte aos recursos de automação.
    """

    console = create_console()

    assert console.supports_automation() is True


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    console = create_console()

    representation = repr(console)

    assert "HeritageD" in representation
    assert "model='Heritage-D'" in representation
    assert "ip='192.168.0.20'" in representation
    assert "online=True" in representation
