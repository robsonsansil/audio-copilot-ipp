"""
Tests for Official Driver Plugin
Solid State Logic

Constants.
"""

from src.official_drivers.ssl.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer():
    """
    Deve retornar o fabricante correto.
    """

    assert MANUFACTURER == "Solid State Logic"


def test_plugin_name():
    """
    Deve retornar o nome correto do plugin.
    """

    assert PLUGIN_NAME == "SSL Official Driver Plugin"


def test_plugin_version():
    """
    Deve retornar a versão correta.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families():
    """
    Deve retornar as famílias suportadas.
    """

    assert SUPPORTED_FAMILIES == (
        "Live Series",
    )


def test_supported_families_type():
    """
    As famílias devem ser uma tupla.
    """

    assert isinstance(SUPPORTED_FAMILIES, tuple)


def test_supported_families_not_empty():
    """
    Deve existir pelo menos uma família suportada.
    """

    assert len(SUPPORTED_FAMILIES) > 0


def test_live_series_present():
    """
    Deve conter a família Live Series.
    """

    assert "Live Series" in SUPPORTED_FAMILIES

