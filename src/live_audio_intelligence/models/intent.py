"""
Audio Copilot IPP

I-105.1 — Live Audio Intelligence
Model: Intent

Representa uma intenção estimada pelo sistema a partir da
combinação de múltiplos eventos detectados.

Responsabilidades:
- identificar a intenção;
- armazenar evidências;
- transportar informações para os demais motores.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Intent:
    """
    Modelo oficial de uma intenção estimada pelo
    Live Audio Intelligence.
    """

    name: str
    evidences: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "Intent("
            f"name={self.name!r}, "
            f"evidences={len(self.evidences)})"
        )