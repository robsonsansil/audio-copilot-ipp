"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Motor responsável por
coordenar todo o fluxo
de tomada de decisão.

O Decision Engine NÃO
executa alterações na
mesa de som.

Sua única responsabilidade
é transformar um
Decision Context em um
Decision Plan válido.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from decision_engine.decision_builder import (
    DecisionBuilder,
)
from decision_engine.decision_planner import (
    DecisionPlanner,
)
from decision_engine.decision_prioritizer import (
    DecisionPrioritizer,
)
from decision_engine.decision_strategy import (
    DecisionStrategy,
)
from decision_engine.decision_validator import (
    DecisionValidator,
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
class DecisionEngine:
    """
    Coordena todas as
    etapas do processo
    de decisão.
    """

    strategy: DecisionStrategy = field(
        default_factory=DecisionStrategy,
    )

    builder: DecisionBuilder = field(
        default_factory=DecisionBuilder,
    )

    validator: DecisionValidator = field(
        default_factory=DecisionValidator,
    )

    prioritizer: DecisionPrioritizer = field(
        default_factory=DecisionPrioritizer,
    )

    planner: DecisionPlanner = field(
        default_factory=DecisionPlanner,
    )

    def run(
        self,
        context: DecisionContext,
    ) -> DecisionPlan:
        """
        Executa todo o
        fluxo do motor de
        decisão.
        """

        plan = self.builder.build(
            self.strategy,
            context,
        )

        if (
            not self.validator.validate(
                plan
            )
        ):
            return DecisionPlan()

        return self.planner.plan(
            plan
        )

    def validate(
        self,
        plan: DecisionPlan,
    ) -> bool:
        """
        Valida um plano.
        """

        return self.validator.validate(
            plan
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
        Ordena uma lista
        de planos por
        prioridade.
        """

        return (
            self.prioritizer.prioritize(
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
            self.prioritizer.highest(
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
            self.prioritizer.lowest(
                plans
            )
        )

    def clear_validation(
        self,
    ) -> None:
        """
        Limpa o resultado
        da última
        validação.
        """

        self.validator.clear()

    @property
    def has_errors(
        self,
    ) -> bool:
        """
        Indica se a última
        validação possui
        erros.
        """

        return (
            self.validator.has_errors
        )

    @property
    def has_warnings(
        self,
    ) -> bool:
        """
        Indica se a última
        validação possui
        avisos.
        """

        return (
            self.validator.has_warnings
        )

    @property
    def errors(
        self,
    ) -> list[
        str
    ]:
        """
        Retorna os erros
        da última
        validação.
        """

        return (
            self.validator.errors
        )

    @property
    def warnings(
        self,
    ) -> list[
        str
    ]:
        """
        Retorna os avisos
        da última
        validação.
        """

        return (
            self.validator.warnings
        )