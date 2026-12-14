"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Responsável por ordenar
os planos de decisão.

O Prioritizer nunca cria
nem modifica um plano.

Sua responsabilidade é
apenas definir a ordem
de prioridade.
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
class DecisionPrioritizer:
    """
    Responsável por
    ordenar planos de
    decisão.
    """

    def prioritize(
        self,
        plans: list[
            DecisionPlan
        ],
    ) -> list[
        DecisionPlan
    ]:
        """
        Retorna os planos
        ordenados pela
        prioridade.

        A prioridade é
        obtida através do
        metadado
        'priority'.

        Quanto maior o
        valor, maior a
        prioridade.
        """

        return sorted(
            plans,
            key=lambda plan: (
                int(
                    plan.get_metadata(
                        "priority",
                        0,
                    )
                )
            ),
            reverse=True,
        )

    def highest(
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

        ordered = (
            self.prioritize(
                plans
            )
        )

        if (
            not ordered
        ):
            return None

        return (
            ordered[0]
        )

    def lowest(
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

        ordered = (
            self.prioritize(
                plans
            )
        )

        if (
            not ordered
        ):
            return None

        return (
            ordered[-1]
        )

    def is_empty(
        self,
        plans: list[
            DecisionPlan
        ],
    ) -> bool:
        """
        Indica se não
        existem planos.
        """

        return (
            len(
                plans
            )
            == 0
        )