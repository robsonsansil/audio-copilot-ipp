"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for driver.
"""

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
)
from src.official_drivers.yamaha.driver import (
    YamahaDriver,
)


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    driver = YamahaDriver()

    assert driver.manufacturer() == MANUFACTURER


def test_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    driver = YamahaDriver()

    assert driver.plugin_name() == PLUGIN_NAME


def test_version() -> None:
    """
    Deve retornar a versÃ£o do plugin.
    """

    driver = YamahaDriver()

    assert driver.version() == PLUGIN_VERSION


def test_connect_returns_false() -> None:
    """
    Nesta implementaÃ§Ã£o inicial connect() deve retornar False.
    """

    driver = YamahaDriver()

    assert driver.connect() is False


def test_disconnect_returns_true() -> None:
    """
    Nesta implementaÃ§Ã£o inicial disconnect() deve retornar True.
    """

    driver = YamahaDriver()

    assert driver.disconnect() is True


def test_is_connected_returns_false() -> None:
    """
    Nesta implementaÃ§Ã£o inicial não existe conexÃ£o ativa.
    """

    driver = YamahaDriver()

    assert driver.is_connected() is False


def test_repr() -> None:
    """
    Deve gerar a representaÃ§Ã£o textual correta.
    """

    driver = YamahaDriver()

    assert repr(driver) == (
        "YamahaDriver("
        f"manufacturer='{MANUFACTURER}', "
        f"plugin='{PLUGIN_NAME}', "
        f"version='{PLUGIN_VERSION}')"
    )

