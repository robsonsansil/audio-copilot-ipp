"""
Audio Copilot

M2.3 — Rollback

Define a estrutura base de um Rollback executável pelo
Rollback Engine.

Um Rollback representa a informação necessária para desfazer
uma Action previamente executada.

Esta classe contém apenas os dados do rollback e não implementa
qualquer regra de negócio.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

from src.action_engine.models.action import Action


@dataclass(slots=True)
class Rollback:
    """
    Representa um rollback de uma Action.

    Cada Rollback armazena a Action original juntamente com os
    dados necessários para restaurar o estado anterior.

    Attributes
    ----------
    id:
        Identificador único do rollback.

    action:
        Action que originou este rollback.

    previous_state:
        Estado anterior da console ou do recurso afetado.
    """

    action: Action
    previous_state: dict[str, Any]

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual do rollback.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', action='{self.action.type}')"
        )

