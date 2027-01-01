"""
Testes para decision_engine.py
"""

from __future__ import annotations

from src.decision_engine.action import Action
from src.decision_engine.decision_configuration import (
    DecisionConfiguration,
)
from src.decision_engine.decision_engine import DecisionEngine
from src.decision_engine.decision_status import DecisionStatus
from src.decision_engine.decision_validator import (
    DecisionValidator,
)


class DummyKnowledgeProvider:
    """
    Provedor fictício utilizado apenas para testes.
    """


def test_default_configuration() -> None:
    """
    Deve criar uma configuração padrão.
    """

    engine = DecisionEngine()

    assert isinstance(
        engine.configuration,
        DecisionConfiguration,
    )


def test_custom_configuration() -> None:
    """
    Deve utilizar a configuração fornecida.
    """

    configuration = DecisionConfiguration(
        minimum_confidence=0.75,
    )

    engine = DecisionEngine(
        configuration=configuration,
    )

    assert engine.configuration is configuration


def test_default_validator() -> None:
    """
    Deve criar um validador padrão.
    """

    engine = DecisionEngine()

    assert isinstance(
        engine.validator,
        DecisionValidator,
    )


def test_custom_validator() -> None:
    """
    Deve utilizar o validador fornecido.
    """

    validator = DecisionValidator()

    engine = DecisionEngine(
        validator=validator,
    )

    assert engine.validator is validator


def test_default_knowledge_provider() -> None:
    """
    Por padrão não existe provedor de conhecimento.
    """

    engine = DecisionEngine()

    assert engine.knowledge_provider is None


def test_custom_knowledge_provider() -> None:
    """
    Deve armazenar o provedor informado.
    """

    provider = DummyKnowledgeProvider()

    engine = DecisionEngine(
        knowledge_provider=provider,
    )

    assert engine.knowledge_provider is provider


def test_execute_returns_result() -> None:
    """
    execute() deve retornar um DecisionResult.
    """

    engine = DecisionEngine()

    result = engine.execute()

    assert result.decision is not None


def test_execute_returns_success() -> None:
    """
    A decisão padrão deve possuir status SUCCESS.
    """

    engine = DecisionEngine()

    result = engine.execute()

    assert result.status is DecisionStatus.SUCCESS
    assert result.is_success
    assert not result.is_failure


def test_execute_returns_default_action() -> None:
    """
    A implementação base deve gerar NOTIFY_OPERATOR.
    """

    engine = DecisionEngine()

    result = engine.execute()

    assert (
        result.action_plan.action
        is Action.NOTIFY_OPERATOR
    )


def test_execute_returns_confidence() -> None:
    """
    A decisão padrão deve possuir confiança máxima.
    """

    engine = DecisionEngine()

    result = engine.execute()

    assert result.confidence == 1.0


def test_execute_contains_reason() -> None:
    """
    A decisão deve conter uma justificativa.
    """

    engine = DecisionEngine()

    result = engine.execute()

    assert (
        result.action_plan.reason.title
        == "Decisão padrão"
    )

    assert (
        "Nenhuma estratégia específica"
        in result.action_plan.reason.description
    )


def test_execute_has_medium_priority() -> None:
    """
    A decisão padrão deve utilizar prioridade média.
    """

    engine = DecisionEngine()

    result = engine.execute()

    assert (
        result.action_plan.priority
        == result.action_plan.priority.medium()
    )


