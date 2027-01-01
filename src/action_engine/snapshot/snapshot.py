"""
Audio Copilot

M2.4 — Snapshot

Define a estrutura base de um Snapshot utilizado pelo
Snapshot Engine.

Um Snapshot representa o estado de uma Action ou de um
recurso da console em determinado momento.

Esta classe contém apenas os dados do Snapshot e não
implementa qualquer regra de negócio.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import uuid4


@dataclass(slots=True)
class Snapshot:
    """
    Representa um Snapshot do Action Engine.

    Cada Snapshot armazena o estado necessário para permitir
    um futuro processo de rollback.

    Attributes
    ----------
    id:
        Identificador único do Snapshot.

    state:
        Estado armazenado.

    created_at:
        Data e hora de criação do Snapshot.
    """

    state: dict[str, Any]

    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=datetime.now)

    def __repr__(self) -> str:
        """
        Representação textual do Snapshot.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}')"
        )

