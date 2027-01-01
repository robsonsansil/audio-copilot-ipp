"""
test_safety_engine.py

Testes unitários do módulo safety_engine.py.
"""

from __future__ import annotations

import pytest

from src.decision_engine.action import Action
from src.decision_engine.action_plan import ActionPlan
from src.decision_engine.decision import Decision
from src.decision_engine.decision_reason import DecisionReason
from src.decision_engine.decision_status import DecisionStatus
from src.decision_engine.priority import Priority
from src.safety_engine.exceptions import (
    InvalidSafetyConfigurationError,
)
from src.safety_engine.safety_configuration import (
    SafetyConfiguration,
)
from src.safety_engine.safety_engine import SafetyEngine
from src.safety_engine.safety_mode import SafetyMode


def create_decision(
    confidence: float,
) -> Decision:
    """
    Cria uma decisão para os testes.
    """
    action_plan = ActionPlan(
        action=Action.MUTE,
        priority=Priority.medium(),
        reason=DecisionReason(
            title="Unit Test",
            description="Unit test decision.",
        ),
    )

    return Decision(
        action_plan=action_plan,
        status=DecisionStatus.SUCCESS,
        confidence=confidence,
    )


def test_create_default_engine() -> None:
    """
    Deve criar o Safety Engine com configuração padrão.
    """
    engine = SafetyEngine()

    assert isinstance(
        engine.configuration,
        SafetyConfiguration,
    )

    assert (
        engine.configuration.mode
        is SafetyMode.MONITORING
    )

    assert (
        engine.configuration.minimum_confidence
        == 0.80
    )


def test_create_custom_engine() -> None:
    """
    Deve aceitar configuração personalizada.
    """
    configuration = SafetyConfiguration(
        mode=SafetyMode.AUTOMATIC,
        minimum_confidence=0.95,
    )

    engine = SafetyEngine(configuration)

    assert engine.configuration is configuration


def test_validate_approved_decision() -> None:
    """
    Deve aprovar decisão acima do limite mínimo.
    """
    engine = SafetyEngine()

    result = engine.validate(
        create_decision(0.95),
    )

    assert result.allowed is True
    assert result.approved is True
    assert result.blocked is False

    assert result.rule.name == "Approved"

    assert (
        result.message
        == "Decision approved."
    )


def test_validate_blocked_decision() -> None:
    """
    Deve bloquear decisão abaixo do limite mínimo.
    """
    engine = SafetyEngine()

    result = engine.validate(
        create_decision(0.50),
    )

    assert result.allowed is False
    assert result.approved is False
    assert result.blocked is True

    assert (
        result.rule.name
        == "Minimum Confidence"
    )

    assert (
        result.message
        == "Decision confidence is below "
        "the configured minimum."
    )


def test_validate_without_configuration() -> None:
    """
    Deve lançar exceção quando não existir configuração.
    """
    engine = SafetyEngine()

    engine._configuration = None  # type: ignore[assignment]

    with pytest.raises(
        InvalidSafetyConfigurationError,
        match="Safety configuration is not defined.",
    ):
        engine.validate(
            create_decision(0.90),
        )


def test_is_allowed_returns_true() -> None:
    """
    Deve retornar True quando a decisão for aprovada.
    """
    engine = SafetyEngine()

    assert engine.is_allowed(
        create_decision(0.90),
    )


def test_is_allowed_returns_false() -> None:
    """
    Deve retornar False quando a decisão for bloqueada.
    """
    engine = SafetyEngine()

    assert not engine.is_allowed(
        create_decision(0.20),
    )


