"""
Audio Copilot IPP
Action Engine - Action

M2.1 — Models

Representa uma ação que será executada pelo Action Engine.

Este modelo contém exclusivamente os dados necessários para descrever
uma ação. Nenhuma lógica de execução deverá ser implementada neste
módulo.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

from src.action_engine.models.action_context import ActionContext
from src.action_engine.models.action_status import ActionStatus
from src.action_engine.models.action_type import ActionType


@dataclass(frozen=True, slots=True)
class Action:
    """
    Representa uma ação do Action Engine.

    Attributes
    ----------
    id:
        Identificador único da ação.

    type:
        Tipo oficial da ação.

    channel:
        Canal da console onde a ação será aplicada.

    parameters:
        Parâmetros específicos da ação.

    context:
        Contexto de execução.

    priority:
        Prioridade da fila de execução.

    status:
        Estado atual da ação.
    """

    id: str = field(default_factory=lambda: str(uuid4()))

    type: ActionType = ActionType.GAIN

    channel: int = 0

    parameters: dict[str, Any] = field(default_factory=dict)

    context: ActionContext = field(default_factory=ActionContext)

    priority: int = 0

    status: ActionStatus = ActionStatus.PENDING

    def __repr__(self) -> str:
        return (
            "Action("
            f"id={self.id!r}, "
            f"type={self.type.value!r}, "
            f"channel={self.channel}, "
            f"priority={self.priority}, "
            f"status={self.status.value!r})"
        )
