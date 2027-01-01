"""
Audio Copilot

Official Driver Plugin
Midas

M32 console tests.
"""

from src.official_drivers.midas.m32.m32 import (
    M32,
)
from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


def create_console(
    **kwargs,
) -> M32:
    """
    Cria uma console M32 para testes.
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

    return M32(
        console=ConsoleInfo(**info),
    )


def test_product_name() -> None:
    """
    Deve retornar o nome comercial.
    """

    console = create_console()

    assert console.product_name() == "M32"


def test_supports_dca() -> None:
    """
    Deve indicar suporte a DCA.
    """

    console = create_console()

    assert console.supports_dca() is True


def test_supports_matrix() -> None:
    """
    Deve indicar suporte a matrizes.
    """

    console = create_console()

    assert console.supports_matrix() is True


def test_supports_effects() -> None:
    """
    Deve indicar suporte a efeitos.
    """

    console = create_console()

    assert console.supports_effects() is True


def test_supports_automix() -> None:
    """
    Deve indicar suporte ao Automix.
    """

    console = create_console()

    assert console.supports_automix() is True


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


def test_is_online() -> None:
    """
    Deve indicar que a console está online.
    """

    console = create_console()

    assert console.is_online() is True


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    console = create_console()

    representation = repr(console)

    assert "M32" in representation
    assert "model='M32'" in representation
    assert "ip='192.168.0.10'" in representation
    assert "online=True" in representation
