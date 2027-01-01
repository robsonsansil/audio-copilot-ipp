"""
test_safety_rule.py

Testes unitários do módulo safety_rule.py.
"""

from __future__ import annotations

import pytest

from src.safety_engine.safety_rule import SafetyRule


def test_create_safety_rule() -> None:
    """
    Deve criar uma regra válida.
    """
    rule = SafetyRule(
        name="Minimum Confidence",
    )

    assert rule.name == "Minimum Confidence"
    assert rule.enabled is True


def test_create_disabled_safety_rule() -> None:
    """
    Deve permitir criar uma regra desabilitada.
    """
    rule = SafetyRule(
        name="Critical Channel Protection",
        enabled=False,
    )

    assert rule.name == "Critical Channel Protection"
    assert rule.enabled is False


def test_strip_rule_name() -> None:
    """
    Deve remover espaços extras do nome.
    """
    rule = SafetyRule(
        name="   Minimum Confidence   ",
    )

    assert rule.name == "Minimum Confidence"


@pytest.mark.parametrize(
    "name",
    [
        "",
        "   ",
    ],
)
def test_invalid_rule_name(
    name: str,
) -> None:
    """
    Não deve permitir nome vazio.
    """
    with pytest.raises(
        ValueError,
        match="Rule name cannot be empty.",
    ):
        SafetyRule(name=name)


def test_safety_rule_equality() -> None:
    """
    Regras com os mesmos valores devem ser iguais.
    """
    rule1 = SafetyRule(
        name="Minimum Confidence",
    )

    rule2 = SafetyRule(
        name="Minimum Confidence",
    )

    assert rule1 == rule2


def test_safety_rule_repr() -> None:
    """
    Deve possuir representação textual.
    """
    rule = SafetyRule(
        name="Minimum Confidence",
    )

    representation = repr(rule)

    assert "SafetyRule" in representation
    assert "Minimum Confidence" in representation
    assert "enabled=True" in representation


