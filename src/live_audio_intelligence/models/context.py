"""
Audio Copilot IPP

I-105.1 — Live Audio Intelligence
Model: Context

Representa o contexto operacional atual do ambiente.

Responsabilidades:
- identificar o contexto atual;
- transportar informações para os demais motores;
- permitir decisões contextualizadas.

Este modelo não possui regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Context:
    """
    Modelo oficial do contexto operacional utilizado pelo
    Live Audio Intelligence.
    """

    name: str
    metadata: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            "Context("
            f"name={self.name!r})"
        )