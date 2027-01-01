"""
decision_report.py

Define o relatório gerado pelo Decision Engine.

O DecisionReport representa um resumo textual da decisão produzida pelo
Decision Engine. Ele é destinado a auditoria, diagnóstico e registro em
logs, não participando diretamente do processo de tomada de decisão.

Este objeto é imutável.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from .decision import Decision


@dataclass(frozen=True, slots=True)
class DecisionReport:
    """
    Relatório de uma decisão produzida pelo Decision Engine.
    """

    decision: Decision
    created_at: datetime

    @property
    def action(self):
        """
        Retorna a ação da decisão.
        """
        return self.decision.action_plan.action

    @property
    def priority(self):
        """
        Retorna a prioridade da decisão.
        """
        return self.decision.action_plan.priority

    @property
    def status(self):
        """
        Retorna o status da decisão.
        """
        return self.decision.status

    @property
    def confidence(self) -> float:
        """
        Retorna o índice de confiança.
        """
        return self.decision.confidence

    @property
    def reason(self):
        """
        Retorna a justificativa da decisão.
        """
        return self.decision.action_plan.reason

    def __str__(self) -> str:
        return (
            "DecisionReport("
            f"action={self.action.value}, "
            f"status={self.status.value}, "
            f"confidence={self.confidence:.2f}, "
            f"created_at={self.created_at.isoformat()}"
            ")"
        )

