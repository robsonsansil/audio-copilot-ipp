"""
Audio Copilot

Official Driver Plugin
Waves

Constants tests.
"""

from src.official_drivers.waves.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    assert MANUFACTURER == "Waves"


def test_plugin_name() -> None:
    """
    Deve possuir o nome correto do plugin.
    """

    assert PLUGIN_NAME == "Waves Official Driver Plugin"


def test_plugin_version() -> None:
    """
    Deve possuir a versão inicial.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families_type() -> None:
    """
    A lista de famílias deve ser uma tupla.
    """

    assert isinstance(SUPPORTED_FAMILIES, tuple)


def test_supported_families_length() -> None:
    """
    Deve possuir exatamente uma família suportada.
    """

    assert len(SUPPORTED_FAMILIES) == 1


def test_supported_family() -> None:
    """
    Deve suportar a família eMotion LV1.
    """

    assert SUPPORTED_FAMILIES == (
        "eMotion LV1",
    )

