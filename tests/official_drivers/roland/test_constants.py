"""
Tests for Roland constants.
"""

from src.official_drivers.roland.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    assert MANUFACTURER == "Roland"


def test_plugin_name() -> None:
    """
    Deve possuir o nome correto do plugin.
    """

    assert PLUGIN_NAME == "Roland Official Driver Plugin"


def test_plugin_version() -> None:
    """
    Deve possuir a versão inicial correta.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families_type() -> None:
    """
    SUPPORTED_FAMILIES deve ser uma tupla.
    """

    assert isinstance(SUPPORTED_FAMILIES, tuple)


def test_supported_families_count() -> None:
    """
    Deve existir apenas uma família suportada inicialmente.
    """

    assert len(SUPPORTED_FAMILIES) == 1


def test_supported_families_content() -> None:
    """
    Deve conter a família V-Mixing Series.
    """

    assert SUPPORTED_FAMILIES == (
        "V-Mixing Series",
    )

