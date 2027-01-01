"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for constants.
"""

from src.official_drivers.digico.constants import (
    MANUFACTURER,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
)


def test_manufacturer() -> None:
    """
    Deve possuir o fabricante correto.
    """

    assert MANUFACTURER == "DiGiCo"


def test_plugin_name() -> None:
    """
    Deve possuir o nome correto do plugin.
    """

    assert PLUGIN_NAME == "DiGiCo Official Driver Plugin"


def test_plugin_version() -> None:
    """
    Deve possuir a versão correta.
    """

    assert PLUGIN_VERSION == "1.0.0"


def test_supported_families_type() -> None:
    """
    A lista de famílias deve ser uma tupla.
    """

    assert isinstance(SUPPORTED_FAMILIES, tuple)


def test_supported_families_count() -> None:
    """
    Deve possuir exatamente três famílias.
    """

    assert len(SUPPORTED_FAMILIES) == 3


def test_supported_families_values() -> None:
    """
    Deve conter todas as famílias suportadas.
    """

    assert SUPPORTED_FAMILIES == (
        "Quantum Series",
        "SD Series",
        "S Series",
    )


def test_family_quantum_exists() -> None:
    """
    Deve conter a família Quantum Series.
    """

    assert "Quantum Series" in SUPPORTED_FAMILIES


def test_family_sd_exists() -> None:
    """
    Deve conter a família SD Series.
    """

    assert "SD Series" in SUPPORTED_FAMILIES


def test_family_s_exists() -> None:
    """
    Deve conter a família S Series.
    """

    assert "S Series" in SUPPORTED_FAMILIES

