"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Responsável por construir
um Decision Plan a partir
de uma Decision Strategy.

O Builder não toma
decisões.

Sua responsabilidade é
delegar a construção do
plano para a estratégia
selecionada.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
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


@dataclass(
    slots=True,
)
class DecisionBuilder:
    """
    Responsável por
    construir um
    Decision Plan
    utilizando uma
    Decision Strategy.
    """

    def build(
        self,
        strategy: DecisionStrategy,
        context: DecisionContext,
    ) -> DecisionPlan:
        """
        Constrói um
        Decision Plan.

        Caso a estratégia
        esteja desabilitada
        ou não suporte o
        contexto, retorna
        um plano vazio.
        """

        if (
            not strategy.is_enabled
        ):
            return (
                DecisionPlan()
            )

        if (
            not strategy.supports(
                context
            )
        ):
            return (
                DecisionPlan()
            )

        return (
            strategy.build(
                context
            )
        )