"""
decision_reason.py

Define a justificativa de uma decisão produzida pelo Decision Engine.

Uma DecisionReason descreve, de forma legível para humanos, por que uma
determinada ação foi escolhida. Ela pode ser utilizada em relatórios,
logs, auditorias e interfaces de diagnóstico.

Esta classe não contém regras de negócio; apenas representa a explicação
associada a uma decisão.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DecisionReason:
    """
    Representa a justificativa de uma decisão.
    """

    title: str
    description: str = ""

    @property
    def has_description(self) -> bool:
        """
        Indica se existe uma descrição detalhada.
        """
        return bool(self.description.strip())

    def __str__(self) -> str:
        if self.has_description:
            return f"{self.title}: {self.description}"
        return self.title

