"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Model: Context

Representa o contexto operacional atual estimado pelo sistema
a partir da correlação de múltiplas intenções produzidas pelo
Context Engine.

Responsabilidades:
- identificar o contexto atual;
- registrar o nível de confiança;
- registrar o instante da identificação;
- transportar metadados.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any


@dataclass(slots=True)
class Context:
    """
    Modelo oficial de contexto do Live Audio Intelligence.
    """

    context_type: str
    confidence: float = 0.0
    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "Context("
            f"context_type={self.context_type!r}, "
            f"confidence={self.confidence})"
        )

