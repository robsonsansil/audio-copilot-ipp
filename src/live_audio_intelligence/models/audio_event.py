"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Model: AudioEvent

Representa um evento detectado durante o monitoramento
contínuo do sistema.

Responsabilidades:
- identificar o tipo do evento;
- armazenar informações do canal;
- registrar horário;
- armazenar intensidade;
- transportar metadados.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any


@dataclass(slots=True)
class AudioEvent:
    """
    Modelo oficial de evento do Live Audio Intelligence.
    """

    event_type: str
    channel: int
    intensity: float = 0.0
    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "AudioEvent("
            f"event_type={self.event_type!r}, "
            f"channel={self.channel}, "
            f"intensity={self.intensity})"
        )

