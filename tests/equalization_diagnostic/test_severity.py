"""
Testes para EqualizationSeverity.
"""

from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


def test_ok_value():
    assert EqualizationSeverity.OK.value == 0


def test_info_value():
    assert EqualizationSeverity.INFO.value == 1


def test_warning_value():
    assert EqualizationSeverity.WARNING.value == 2


def test_critical_value():
    assert EqualizationSeverity.CRITICAL.value == 3


def test_string_representation():
    assert str(EqualizationSeverity.OK) == "Ok"
    assert str(EqualizationSeverity.INFO) == "Info"
    assert str(EqualizationSeverity.WARNING) == "Warning"
    assert str(EqualizationSeverity.CRITICAL) == "Critical"


