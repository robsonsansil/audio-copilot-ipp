"""
Audio Copilot

Official Driver Plugin
Duonn

Tests for constants.
"""

from src.official_drivers.duonn.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer():
    """
    Verifica o fabricante.
    """

    assert MANUFACTURER == "Duonn"


def test_plugin_name():
    """
    Verifica o nome do plugin.
    """

    assert PLUGIN_NAME == "Duonn Official Driver Plugin"


def test_plugin_version():
    """
    Verifica a versÃ£o do plugin.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families_type():
    """
    Verifica se as famÃ­lias suportadas sÃ£o uma tupla.
    """

    assert isinstance(SUPPORTED_FAMILIES, tuple)


def test_supported_families_length():
    """
    Verifica a quantidade de famÃ­lias suportadas.
    """

    assert len(SUPPORTED_FAMILIES) == 2


def test_contains_atrium_series():
    """
    Verifica suporte Ã  famÃ­lia Atrium Series.
    """

    assert "Atrium Series" in SUPPORTED_FAMILIES


def test_contains_axios_series():
    """
    Verifica suporte Ã  famÃ­lia Axios Series.
    """

    assert "Axios Series" in SUPPORTED_FAMILIES
