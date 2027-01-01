"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Model: AssistanceResult

Representa o resultado produzido por uma assistência
inteligente do Live Audio Intelligence.

Responsabilidades:
- indicar sucesso ou falha;
- transportar mensagens;
- armazenar informações adicionais.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class AssistanceResult:
    """
    Modelo oficial do resultado de uma assistência
    inteligente executada pelo Live Audio Intelligence.
    """

    success: bool
    message: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "AssistanceResult("
            f"success={self.success}, "
            f"message={self.message!r})"
        )

