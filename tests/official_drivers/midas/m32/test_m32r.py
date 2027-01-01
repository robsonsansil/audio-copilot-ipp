"""
Audio Copilot

Official Driver Plugin
Midas

M32R console tests.
"""

from src.official_drivers.midas.m32.m32r import (
    M32R,
)
from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


def create_console(
    **kwargs,
) -> M32R:
    """
    Cria uma console M32R para testes.
    """

    info = {
        "manufacturer": "Midas",
        "family": "M32",
        "model": "M32R",
        "firmware": "4.09",
        "serial_number": "MIDAS123456",
        "ip_address": "192.168.0.10",
        "online": True,
    }

    info.update(kwargs)

    return M32R(
        console=ConsoleInfo(**info),
    )


def test_product_name() -> None:
    """
    Deve retornar o nome comercial da console.
    """

    console = create_console()

    assert console.product_name() == "M32R"


def test_supports_dca() -> None:
    """
    Deve indicar suporte a grupos DCA.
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
    Deve indicar suporte a racks de efeitos.
    """

    console = create_console()

    assert console.supports_effects() is True


def test_supports_automix() -> None:
    """
    Deve indicar suporte ao Automix.
    """

    console = create_console()

    assert console.supports_automix() is True


def test_inherits_model() -> None:
    """
    Deve herdar o método model da classe base.
    """

    console = create_console()

    assert console.model() == "M32R"


def test_inherits_endpoint() -> None:
    """
    Deve herdar o método endpoint da classe base.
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

    assert "M32R" in representation
    assert "model='M32R'" in representation
    assert "ip='192.168.0.10'" in representation
    assert "online=True" in representation
