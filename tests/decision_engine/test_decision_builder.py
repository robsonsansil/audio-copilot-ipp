"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionBuilder.
"""

from decision_engine.decision_builder import (
    DecisionBuilder,
)
from decision_engine.decision_strategy import (
    DecisionStrategy,
)
from decision_engine.models.decision_context import (
    DecisionContext,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def _context() -> DecisionContext:
    """
    Cria um contexto
    simples para os
    testes.
    """

    return (
        DecisionContext()
    )


def test_build_returns_plan() -> None:
    """
    Deve construir um
    Decision Plan.
    """

    strategy = (
        DecisionStrategy()
    )

    builder = (
        DecisionBuilder()
    )

    plan = builder.build(
        strategy,
        _context(),
    )

    assert isinstance(
        plan,
        DecisionPlan,
    )


def test_build_with_disabled_strategy() -> None:
    """
    Deve retornar um
    plano vazio quando
    a estratégia estiver
    desabilitada.
    """

    strategy = (
        DecisionStrategy()
    )

    strategy.enabled = (
        False
    )

    builder = (
        DecisionBuilder()
    )

    plan = builder.build(
        strategy,
        _context(),
    )

    assert (
        plan.is_empty
    )


def test_build_without_context_support() -> None:
    """
    Deve retornar um
    plano vazio quando
    a estratégia não
    suportar o contexto.
    """

    class UnsupportedStrategy(
        DecisionStrategy,
    ):
        def supports(
            self,
            context: DecisionContext,
        ) -> bool:
            return False

    builder = (
        DecisionBuilder()
    )

    plan = builder.build(
        UnsupportedStrategy(),
        _context(),
    )

    assert (
        plan.is_empty
    )


def test_build_with_supported_strategy() -> None:
    """
    Deve utilizar a
    estratégia para
    construir o plano.
    """

    class CustomStrategy(
        DecisionStrategy,
    ):
        def build(
            self,
            context: DecisionContext,
        ) -> DecisionPlan:

            plan = (
                DecisionPlan(
                    name="Plano",
                    description=(
                        "Teste"
                    ),
                )
            )

            plan.add_action(
                "Executar"
            )

            return plan

    builder = (
        DecisionBuilder()
    )

    plan = builder.build(
        CustomStrategy(),
        _context(),
    )

    assert (
        plan.name
        == "Plano"
    )

    assert (
        plan.total_actions
        == 1
    )


def test_build_multiple_times() -> None:
    """
    Deve permitir
    múltiplas execuções.
    """

    strategy = (
        DecisionStrategy()
    )

    builder = (
        DecisionBuilder()
    )

    plan1 = builder.build(
        strategy,
        _context(),
    )

    plan2 = builder.build(
        strategy,
        _context(),
    )

    assert isinstance(
        plan1,
        DecisionPlan,
    )

    assert isinstance(
        plan2,
        DecisionPlan,
    )


def test_build_returns_new_plan() -> None:
    """
    Cada execução deve
    retornar um novo
    objeto.
    """

    strategy = (
        DecisionStrategy()
    )

    builder = (
        DecisionBuilder()
    )

    plan1 = builder.build(
        strategy,
        _context(),
    )

    plan2 = builder.build(
        strategy,
        _context(),
    )

    assert (
        plan1
        is not plan2
    )


def test_builder_instance() -> None:
    """
    Deve permitir a
    criação da classe.
    """

    builder = (
        DecisionBuilder()
    )

    assert isinstance(
        builder,
        DecisionBuilder,
    )