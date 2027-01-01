"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Model: Intent

Representa uma intenção estimada pelo sistema a partir da
correlação de múltiplas evidências produzidas pelo
Intent Detection.

Responsabilidades:
- identificar a intenção;
- armazenar o canal relacionado;
- registrar o nível de confiança;
- registrar o instante da detecção;
- transportar metadados.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any


@dataclass(slots=True)
class Intent:
    """
    Modelo oficial de intenção do Live Audio Intelligence.
    """

    intent_type: str
    channel: int
    confidence: float = 0.0
    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "Intent("
            f"intent_type={self.intent_type!r}, "
            f"channel={self.channel}, "
            f"confidence={self.confidence})"
        )

