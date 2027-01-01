"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Mute converter.
"""

from src.official_drivers.behringer.converters.mute_converter import (
    BehringerMuteConverter,
)


def test_to_native_returns_same_boolean() -> None:
    """
    Deve converter corretamente o estado de mute para o
    formato nativo.
    """

    converter = BehringerMuteConverter()

    assert converter.to_native(True) is True
    assert converter.to_native(False) is False


def test_from_native_returns_same_boolean() -> None:
    """
    Deve converter corretamente o estado de mute do formato
    nativo para o Audio Copilot.
    """

    converter = BehringerMuteConverter()

    assert converter.from_native(True) is True
    assert converter.from_native(False) is False


def test_toggle_changes_state() -> None:
    """
    Deve inverter o estado de mute.
    """

    converter = BehringerMuteConverter()

    assert converter.toggle(True) is False
    assert converter.toggle(False) is True


def test_is_muted() -> None:
    """
    Deve identificar corretamente quando o canal está em mute.
    """

    converter = BehringerMuteConverter()

    assert converter.is_muted(True) is True
    assert converter.is_muted(False) is False


def test_is_unmuted() -> None:
    """
    Deve identificar corretamente quando o canal não está em
    mute.
    """

    converter = BehringerMuteConverter()

    assert converter.is_unmuted(False) is True
    assert converter.is_unmuted(True) is False
