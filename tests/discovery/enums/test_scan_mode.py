"""
Tests

Audio Copilot

Device Discovery Engine

ScanMode enumeration.
"""

from src.discovery.enums.scan_mode import ScanMode


def test_scan_mode_is_enum() -> None:
    """
    Garante que ScanMode possua todos os modos esperados.
    """

    assert len(ScanMode) == 4


def test_manual() -> None:
    assert ScanMode.MANUAL.value == "manual"


def test_automatic() -> None:
    assert ScanMode.AUTOMATIC.value == "automatic"


def test_periodic() -> None:
    assert ScanMode.PERIODIC.value == "periodic"


def test_on_demand() -> None:
    assert ScanMode.ON_DEMAND.value == "on_demand"


def test_str_returns_value() -> None:
    """
    __str__ deve retornar o valor textual do enum.
    """

    assert str(ScanMode.MANUAL) == "manual"
    assert str(ScanMode.AUTOMATIC) == "automatic"
    assert str(ScanMode.PERIODIC) == "periodic"
    assert str(ScanMode.ON_DEMAND) == "on_demand"

