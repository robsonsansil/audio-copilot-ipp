"""
decision_result.py

Representa o resultado produzido pelo Decision Engine.

O DecisionResult encapsula uma Decision e fornece propriedades de
conveniência para acesso às informações mais utilizadas pelas camadas
superiores da plataforma.

Esta classe é imutável.
"""

from __future__ import annotations

from dataclasses import dataclass

from .action_plan import ActionPlan
from .decision import Decision
from .decision_status import DecisionStatus


@dataclass(frozen=True, slots=True)
class DecisionResult:
    """
    Resultado produzido pelo Decision Engine.
    """

    decision: Decision

    @property
    def action_plan(self) -> ActionPlan:
        """
        Retorna o plano de ação.
        """
        return self.decision.action_plan

    @property
    def status(self) -> DecisionStatus:
        """
        Retorna o status da decisão.
        """
        return self.decision.status

    @property
    def confidence(self) -> float:
        """
        Retorna o nível de confiança.
        """
        return self.decision.confidence

    @property
    def is_success(self) -> bool:
        """
        Indica se a decisão foi produzida com sucesso.
        """
        return self.status.is_success

    @property
    def is_failure(self) -> bool:
        """
        Indica se a decisão falhou.
        """
        return self.status.is_failure

    def __str__(self) -> str:
        return (
            "DecisionResult("
            f"action={self.action_plan.action.value}, "
            f"status={self.status.value}, "
            f"confidence={self.confidence:.2f}"
            ")"
        )

