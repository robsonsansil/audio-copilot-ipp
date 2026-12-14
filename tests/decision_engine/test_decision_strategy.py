"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionStrategy.
"""

from decision_engine.decision_strategy import (
    DecisionStrategy,
)
from decision_engine.models.decision_context import (
    DecisionContext,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def test_default_strategy() -> None:
    """
    Deve criar uma
    estratégia padrão.
    """

    strategy = DecisionStrategy()

    assert strategy.name == ""
    assert strategy.description == ""
    assert strategy.priority == 0
    assert strategy.is_enabled


def test_supports_returns_true() -> None:
    """
    A implementação
    padrão deve aceitar
    qualquer contexto.
    """

    strategy = DecisionStrategy()

    context = DecisionContext()

    assert strategy.supports(
        context
    )


def test_build_returns_plan() -> None:
    """
    Deve produzir um
    DecisionPlan.
    """

    strategy = DecisionStrategy(
        name="Teste",
        description="Estratégia"
    )

    context = DecisionContext()

    plan = strategy.build(
        context
    )

    assert isinstance(
        plan,
        DecisionPlan,
    )

    assert (
        plan.name
        == "Teste"
    )

    assert (
        plan.description
        == "Estratégia"
    )


def test_disable_strategy() -> None:
    """
    Deve desabilitar a
    estratégia.
    """

    strategy = DecisionStrategy()

    strategy.disable()

    assert (
        not strategy.is_enabled
    )


def test_enable_strategy() -> None:
    """
    Deve habilitar a
    estratégia.
    """

    strategy = DecisionStrategy()

    strategy.disable()

    strategy.enable()

    assert (
        strategy.is_enabled
    )


def test_priority_value() -> None:
    """
    Deve manter a
    prioridade
    informada.
    """

    strategy = DecisionStrategy(
        priority=10,
    )

    assert (
        strategy.priority
        == 10
    )


def test_custom_information() -> None:
    """
    Deve armazenar
    nome e descrição.
    """

    strategy = DecisionStrategy(
        name="Feedback",
        description=(
            "Detecta feedback"
        ),
    )

    assert (
        strategy.name
        == "Feedback"
    )

    assert (
        strategy.description
        == "Detecta feedback"
    )