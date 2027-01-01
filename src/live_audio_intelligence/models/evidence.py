"""
I-105.1 — Evidence Model

Representa uma evidência técnica produzida pelo módulo Audio Analysis.

Este modelo não interpreta o significado da evidência nem executa qualquer
regra de negócio. Sua única responsabilidade é transportar informações entre
os motores do Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any


@dataclass(slots=True)
class Evidence:
    """
    Representa uma evidência técnica detectada durante a análise do áudio.

    Exemplos:
        - breathing
        - rms_growth
        - spectral_peak
        - microphone_movement
        - pick_attack
        - stick_attack
        - silence
        - transient
    """

    evidence_type: str
    channel: int
    value: float = 0.0
    confidence: float = 0.0
    timestamp: datetime = field(default_factory=lambda: datetime.now(UTC))
    metadata: dict[str, Any] = field(default_factory=dict)

