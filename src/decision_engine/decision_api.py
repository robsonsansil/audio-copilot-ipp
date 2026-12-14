"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

API pública do
Decision Engine.

Responsável por
fornecer uma interface
simples para execução
do motor de decisão.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from decision_engine.decision_engine import (
    DecisionEngine,
)
from decision_engine.models.decision_context import (
    DecisionContext,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


@dataclass(
    slots=True,
)
class DecisionAPI:
    """
    Interface pública do
    Decision Engine.

    Encapsula toda a
    execução do motor
    de decisão.
    """

    engine: (
        DecisionEngine
    ) = field(
        default_factory=(
            DecisionEngine
        ),
    )

    def execute(
        self,
        context: DecisionContext,
    ) -> DecisionPlan:
        """
        Executa o
        Decision Engine.
        """

        return (
            self.engine.run(
                context
            )
        )

    def validate(
        self,
        plan: DecisionPlan,
    ) -> bool:
        """
        Valida um plano
        de decisão.
        """

        return (
            self.engine.validate(
                plan
            )
        )

    def prioritize(
        self,
        plans: list[
            DecisionPlan
        ],
    ) -> list[
        DecisionPlan
    ]:
        """
        Ordena os planos
        por prioridade.
        """

        return (
            self.engine.prioritize(
                plans
            )
        )

    def highest_priority(
        self,
        plans: list[
            DecisionPlan
        ],
    ) -> DecisionPlan | None:
        """
        Retorna o plano
        de maior
        prioridade.
        """

        return (
            self.engine.highest_priority(
                plans
            )
        )

    def lowest_priority(
        self,
        plans: list[
            DecisionPlan
        ],
    ) -> DecisionPlan | None:
        """
        Retorna o plano
        de menor
        prioridade.
        """

        return (
            self.engine.lowest_priority(
                plans
            )
        )