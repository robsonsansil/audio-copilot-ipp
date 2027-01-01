"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Model: Assistance

Representa uma assistência inteligente disponível no
Live Audio Intelligence.

Responsabilidades:
- identificar a assistência;
- armazenar configurações;
- transportar parâmetros.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Assistance:
    """
    Modelo oficial de uma assistência inteligente.

    Exemplos:
    - Smart Unmute
    - Smart Mute
    - Smart Gain
    - Smart HPF
    - Smart LPF
    - Smart EQ
    - Smart Compressor
    - Smart Gate
    - Smart AUX
    - Smart FX
    - Smart Routing
    - Smart Recovery
    - Smart Monitor
    """

    name: str
    enabled: bool = True
    parameters: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "Assistance("
            f"name={self.name!r}, "
            f"enabled={self.enabled})"
        )

