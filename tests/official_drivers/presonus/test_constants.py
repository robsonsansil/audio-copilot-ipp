"""
Audio Copilot

Official Driver Plugin
PreSonus

Constants tests.
"""

from src.official_drivers.presonus.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante correto.
    """

    assert MANUFACTURER == "PreSonus"


def test_plugin_name() -> None:
    """
    Deve retornar o nome correto do plugin.
    """

    assert PLUGIN_NAME == "PreSonus Official Driver Plugin"


def test_plugin_version() -> None:
    """
    Deve retornar a versão correta.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families() -> None:
    """
    Deve retornar as famílias suportadas.
    """

    assert SUPPORTED_FAMILIES == (
        "StudioLive Series",
    )


def test_supported_families_type() -> None:
    """
    As famílias suportadas devem ser uma tupla.
    """

    assert isinstance(SUPPORTED_FAMILIES, tuple)


def test_supported_families_length() -> None:
    """
    Deve existir exatamente uma família suportada.
    """

    assert len(SUPPORTED_FAMILIES) == 1

