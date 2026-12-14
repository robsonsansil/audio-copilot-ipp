"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Representa uma estratégia
de decisão.

A estratégia define como
um conjunto de eventos
deverá ser transformado
em um plano de decisão.

Não executa nenhuma ação.

Sua responsabilidade é
produzir um DecisionPlan.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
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
class DecisionStrategy:
    """
    Classe base para
    estratégias de
    decisão.

    Cada estratégia é
    responsável por
    analisar um contexto
    específico e produzir
    um plano de ação.
    """

    name: str = ""

    description: str = ""

    priority: int = 0

    enabled: bool = (
        True
    )

    def supports(
        self,
        context: DecisionContext,
    ) -> bool:
        """
        Verifica se esta
        estratégia pode
        ser aplicada ao
        contexto atual.

        A implementação
        padrão sempre
        retorna True.
        """

        del context

        return True

    def build(
        self,
        context: DecisionContext,
    ) -> DecisionPlan:
        """
        Constrói um plano
        de decisão.

        Deve ser
        sobrescrito pelas
        classes derivadas.
        """

        del context

        return DecisionPlan(
            name=self.name,
            description=(
                self.description
            ),
        )

    @property
    def is_enabled(
        self,
    ) -> bool:
        """
        Indica se a
        estratégia está
        habilitada.
        """

        return (
            self.enabled
        )

    def enable(
        self,
    ) -> None:
        """
        Habilita a
        estratégia.
        """

        self.enabled = (
            True
        )

    def disable(
        self,
    ) -> None:
        """
        Desabilita a
        estratégia.
        """

        self.enabled = (
            False
        )