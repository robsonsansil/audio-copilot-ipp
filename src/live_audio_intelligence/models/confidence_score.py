"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Model: ConfidenceScore

Representa o nível de confiança de uma intenção estimada.

Responsabilidades:
- armazenar o valor percentual de confiança;
- transportar as evidências utilizadas;
- fornecer informações para validação pelos módulos superiores.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ConfidenceScore:
    """
    Modelo oficial do nível de confiança calculado pelo
    Live Audio Intelligence.
    """

    score: float = 0.0
    evidences: dict[str, float] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "ConfidenceScore("
            f"score={self.score:.2f}, "
            f"evidences={len(self.evidences)})"
        )

