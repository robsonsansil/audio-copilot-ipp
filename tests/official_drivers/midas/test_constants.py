"""
Audio Copilot

Official Driver Plugin
Midas

Constants tests.
"""

from src.official_drivers.midas.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    assert MANUFACTURER == "Midas"


def test_plugin_name() -> None:
    """
    Deve possuir o nome correto do plugin.
    """

    assert PLUGIN_NAME == "Midas Official Driver Plugin"


def test_plugin_version() -> None:
    """
    Deve possuir a versão inicial.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families() -> None:
    """
    Deve possuir todas as famílias suportadas.
    """

    assert SUPPORTED_FAMILIES == (
        "M32 Series",
        "Heritage Series",
        "MR Series",
    )


def test_supported_families_length() -> None:
    """
    Deve possuir exatamente três famílias.
    """

    assert len(SUPPORTED_FAMILIES) == 3


def test_supported_families_contains_m32() -> None:
    """
    Deve suportar a família M32 Series.
    """

    assert "M32 Series" in SUPPORTED_FAMILIES


def test_supported_families_contains_heritage() -> None:
    """
    Deve suportar a família Heritage Series.
    """

    assert "Heritage Series" in SUPPORTED_FAMILIES


def test_supported_families_contains_mr() -> None:
    """
    Deve suportar a família MR Series.
    """

    assert "MR Series" in SUPPORTED_FAMILIES

