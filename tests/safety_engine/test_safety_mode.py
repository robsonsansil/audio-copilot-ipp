"""
test_safety_mode.py

Testes unitários do módulo safety_mode.py.
"""

from __future__ import annotations

import pytest

from src.safety_engine.safety_mode import SafetyMode


@pytest.mark.parametrize(
    ("mode", "expected"),
    [
        (SafetyMode.MONITORING, "monitoring"),
        (SafetyMode.ASSISTED, "assisted"),
        (SafetyMode.SENSITIVE, "sensitive"),
        (SafetyMode.SEMIAUTOMATIC, "semiautomatic"),
        (SafetyMode.AUTOMATIC, "automatic"),
    ],
)
def test_mode_values(
    mode: SafetyMode,
    expected: str,
) -> None:
    """
    Deve possuir os valores oficiais.
    """
    assert mode.value == expected


def test_allows_automatic_actions() -> None:
    """
    Apenas os modos semiautomático e automático permitem ações automáticas.
    """
    assert not SafetyMode.MONITORING.allows_automatic_actions
    assert not SafetyMode.ASSISTED.allows_automatic_actions
    assert not SafetyMode.SENSITIVE.allows_automatic_actions
    assert SafetyMode.SEMIAUTOMATIC.allows_automatic_actions
    assert SafetyMode.AUTOMATIC.allows_automatic_actions


def test_requires_operator_confirmation() -> None:
    """
    Apenas os modos assistido e sensitive exigem confirmação.
    """
    assert not SafetyMode.MONITORING.requires_operator_confirmation
    assert SafetyMode.ASSISTED.requires_operator_confirmation
    assert SafetyMode.SENSITIVE.requires_operator_confirmation
    assert not SafetyMode.SEMIAUTOMATIC.requires_operator_confirmation
    assert not SafetyMode.AUTOMATIC.requires_operator_confirmation


def test_blocks_automatic_execution() -> None:
    """
    Apenas o modo monitoring bloqueia completamente a execução automática.
    """
    assert SafetyMode.MONITORING.blocks_automatic_execution
    assert not SafetyMode.ASSISTED.blocks_automatic_execution
    assert not SafetyMode.SENSITIVE.blocks_automatic_execution
    assert not SafetyMode.SEMIAUTOMATIC.blocks_automatic_execution
    assert not SafetyMode.AUTOMATIC.blocks_automatic_execution


def test_enum_equality() -> None:
    """
    Deve permitir comparação entre membros da enumeração.
    """
    assert SafetyMode.MONITORING == SafetyMode.MONITORING
    assert SafetyMode.AUTOMATIC != SafetyMode.ASSISTED


def test_enum_is_string() -> None:
    """
    Cada membro deve herdar de str.
    """
    assert isinstance(SafetyMode.MONITORING.value, str)


def test_total_number_of_modes() -> None:
    """
    Deve possuir exatamente cinco modos oficiais.
    """
    assert len(SafetyMode) == 5


