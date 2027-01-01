"""
Audio Copilot

Official Driver Plugin
Mackie

Constants tests.
"""

from src.official_drivers.mackie.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    assert MANUFACTURER == "Mackie"


def test_plugin_name() -> None:
    """
    Deve possuir o nome correto do plugin.
    """

    assert PLUGIN_NAME == "Mackie Official Driver Plugin"


def test_plugin_version() -> None:
    """
    Deve possuir a versão inicial correta.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families() -> None:
    """
    Deve possuir a família suportada.
    """

    assert SUPPORTED_FAMILIES == (
        "DL Series",
    )


def test_supported_families_type() -> None:
    """
    A lista de famílias deve ser uma tupla.
    """

    assert isinstance(SUPPORTED_FAMILIES, tuple)

