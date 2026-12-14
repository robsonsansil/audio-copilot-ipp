"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Responsável por montar
o plano final de
decisão.

O Planner recebe um
Decision Plan e o
prepara para consumo
pelas próximas etapas
da plataforma.

Não executa nenhuma
ação na mesa de som.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)

from decision_engine.models.decision_plan import (
    DecisionPlan,
)


@dataclass(
    slots=True,
)
class DecisionPlanner:
    """
    Responsável por
    preparar um plano
    de decisão.
    """

    def build(
        self,
        plan: DecisionPlan,
    ) -> DecisionPlan:
        """
        Retorna um plano
        pronto para ser
        utilizado.

        Nesta primeira
        versão o Planner
        apenas devolve o
        próprio plano.
        """

        return plan

    def is_ready(
        self,
        plan: DecisionPlan,
    ) -> bool:
        """
        Indica se o plano
        possui ações.
        """

        return (
            not plan.is_empty
        )

    def total_actions(
        self,
        plan: DecisionPlan,
    ) -> int:
        """
        Retorna a
        quantidade de
        ações do plano.
        """

        return (
            plan.total_actions
        )

    def clear(
        self,
        plan: DecisionPlan,
    ) -> None:
        """
        Remove todas as
        ações do plano.
        """

        plan.clear()

    def clone(
        self,
        plan: DecisionPlan,
    ) -> DecisionPlan:
        """
        Cria uma cópia do
        plano de decisão.
        """

        copy = DecisionPlan(
            name=plan.name,
            description=plan.description,
        )

        for action in plan.actions:
            copy.add_action(
                action
            )

        for key, value in (
            plan.metadata.items()
        ):
            copy.add_metadata(
                key,
                value,
            )

        return copy