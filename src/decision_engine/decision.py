"""
decision.py

Define a decisão produzida pelo Decision Engine.

Uma Decision representa o resultado lógico da análise realizada pelo
Decision Engine. Ela contém exatamente um ActionPlan, o status da
decisão e um índice de confiança.

A execução da ação não ocorre aqui; ela será realizada posteriormente
pelas camadas responsáveis da plataforma.
"""

from __future__ import annotations

from dataclasses import dataclass

from .action_plan import ActionPlan
from .decision_status import DecisionStatus


@dataclass(frozen=True, slots=True)
class Decision:
    """
    Representa uma decisão produzida pelo Decision Engine.
    """

    action_plan: ActionPlan
    status: DecisionStatus
    confidence: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError(
                "confidence must be between 0.0 and 1.0."
            )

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
            "Decision("
            f"action={self.action_plan.action.value}, "
            f"status={self.status.value}, "
            f"confidence={self.confidence:.2f}"
            ")"
        )

