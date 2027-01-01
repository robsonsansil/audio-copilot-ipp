"""
Testes para decision_validator.py
"""

from __future__ import annotations

import pytest

from src.decision_engine.action import Action
from src.decision_engine.action_plan import ActionPlan
from src.decision_engine.decision import Decision
from src.decision_engine.decision_configuration import (
    DecisionConfiguration,
)
from src.decision_engine.decision_reason import DecisionReason
from src.decision_engine.decision_result import DecisionResult
from src.decision_engine.decision_status import DecisionStatus
from src.decision_engine.decision_validator import (
    DecisionValidator,
)
from src.decision_engine.exceptions import (
    InvalidActionPlanError,
    InvalidDecisionError,
)
from src.decision_engine.priority import Priority


def create_action_plan() -> ActionPlan:
    return ActionPlan(
        action=Action.MUTE,
        priority=Priority.high(),
        reason=DecisionReason(
            title="Teste",
            description="Justificativa de teste.",
        ),
    )


def create_decision() -> Decision:
    return Decision(
        action_plan=create_action_plan(),
        status=DecisionStatus.SUCCESS,
        confidence=0.90,
    )


def create_result() -> DecisionResult:
    return DecisionResult(create_decision())


def test_configuration_property() -> None:
    """
    Deve expor a configuração utilizada.
    """

    configuration = DecisionConfiguration()

    validator = DecisionValidator(configuration)

    assert validator.configuration is configuration


def test_validate_valid_decision() -> None:
    """
    Uma decisão válida não deve gerar exceção.
    """

    validator = DecisionValidator()

    validator.validate(create_decision())


def test_validate_result() -> None:
    """
    Um DecisionResult válido não deve gerar exceção.
    """

    validator = DecisionValidator()

    validator.validate_result(create_result())


def test_validate_none_decision() -> None:
    """
    Decision None deve gerar InvalidDecisionError.
    """

    validator = DecisionValidator()

    with pytest.raises(InvalidDecisionError):
        validator.validate(None)


def test_empty_action_plan_raises_exception() -> None:
    """
    Action.NONE deve ser rejeitada.
    """

    validator = DecisionValidator()

    action_plan = ActionPlan(
        action=Action.NONE,
        priority=Priority.low(),
        reason=DecisionReason("Teste"),
    )

    decision = Decision(
        action_plan=action_plan,
        status=DecisionStatus.SUCCESS,
        confidence=1.0,
    )

    with pytest.raises(InvalidActionPlanError):
        validator.validate(decision)


def test_action_plan_exceeds_limit() -> None:
    """
    Número de parâmetros acima do limite deve ser rejeitado.
    """

    configuration = DecisionConfiguration(
        maximum_action_parameters=1,
    )

    validator = DecisionValidator(configuration)

    action_plan = (
        create_action_plan()
        .add_parameter("gain", 10)
        .add_parameter("mute", True)
    )

    decision = Decision(
        action_plan=action_plan,
        status=DecisionStatus.SUCCESS,
        confidence=1.0,
    )

    with pytest.raises(InvalidActionPlanError):
        validator.validate(decision)


def test_empty_reason_raises_exception() -> None:
    """
    Reason vazio deve ser rejeitado quando não permitido.
    """

    validator = DecisionValidator()

    action_plan = ActionPlan(
        action=Action.MUTE,
        priority=Priority.medium(),
        reason=DecisionReason(""),
    )

    decision = Decision(
        action_plan=action_plan,
        status=DecisionStatus.SUCCESS,
        confidence=1.0,
    )

    with pytest.raises(InvalidActionPlanError):
        validator.validate(decision)


def test_empty_reason_allowed() -> None:
    """
    Deve aceitar reason vazio quando configurado.
    """

    configuration = DecisionConfiguration(
        allow_empty_reason=True,
    )

    validator = DecisionValidator(configuration)

    action_plan = ActionPlan(
        action=Action.MUTE,
        priority=Priority.medium(),
        reason=DecisionReason(""),
    )

    decision = Decision(
        action_plan=action_plan,
        status=DecisionStatus.SUCCESS,
        confidence=1.0,
    )

    validator.validate(decision)


def test_is_valid_returns_true() -> None:
    """
    is_valid deve retornar True para decisões válidas.
    """

    validator = DecisionValidator()

    assert validator.is_valid(create_decision())


def test_is_valid_returns_false() -> None:
    """
    is_valid deve retornar False para decisões inválidas.
    """

    validator = DecisionValidator()

    action_plan = ActionPlan(
        action=Action.NONE,
        priority=Priority.low(),
        reason=DecisionReason("Teste"),
    )

    decision = Decision(
        action_plan=action_plan,
        status=DecisionStatus.SUCCESS,
        confidence=1.0,
    )

    assert not validator.is_valid(decision)


def test_is_result_valid_returns_true() -> None:
    """
    is_result_valid deve retornar True para resultados válidos.
    """

    validator = DecisionValidator()

    assert validator.is_result_valid(create_result())


def test_is_result_valid_returns_false() -> None:
    """
    is_result_valid deve retornar False para resultados inválidos.
    """

    validator = DecisionValidator()

    action_plan = ActionPlan(
        action=Action.NONE,
        priority=Priority.low(),
        reason=DecisionReason("Teste"),
    )

    decision = Decision(
        action_plan=action_plan,
        status=DecisionStatus.SUCCESS,
        confidence=1.0,
    )

    result = DecisionResult(decision)

    assert not validator.is_result_valid(result)


