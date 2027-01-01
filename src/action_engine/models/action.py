"""
Audio Copilot
Action Engine - Action

M2.1 — Models

Representa uma Action do Action Engine.

Uma Action descreve uma única operação que poderá ser executada na
console. Ela não contém qualquer lógica de execução, comunicação,
validação ou rollback.

A Action é produzida pelo Decision Engine, aprovada pelo Safety Engine
e posteriormente executada pelo Action Engine.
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
    Representa uma única ação do Action Engine.

    Cada Action pertence a um ActionPlan e representa uma única
    operação que deverá ser executada exatamente na ordem definida pelo
    Decision Engine.

    O ciclo de vida esperado é:

        Decision Engine
                ↓
            ActionPlan
                ↓
          Safety Engine
                ↓
           SafetyResult
                ↓
         Action Engine
                ↓
         Console Driver Framework
                ↓
             Driver
                ↓
             Console
                ↓
        ExecutionResult

    Attributes
    ----------
    id:
        Identificador único da Action.

    plan_id:
        Identificador do ActionPlan ao qual esta Action pertence.

    type:
        Tipo oficial da Action.

    channel:
        Canal da console onde a Action será aplicada.

    parameters:
        Parâmetros específicos da Action.

    context:
        Contexto operacional da execução.

    priority:
        Prioridade utilizada pela fila de execução.

    order:
        Ordem de execução dentro do ActionPlan.

    rollback_allowed:
        Indica se a Action poderá ser revertida automaticamente.

    audit_enabled:
        Indica se a execução deverá gerar registro de auditoria.

    status:
        Estado atual da Action.
    """

    #: Identificador único da Action.
    id: str = field(default_factory=lambda: str(uuid4()))

    #: Identificador do ActionPlan.
    plan_id: str | None = None

    #: Tipo oficial da Action.
    type: ActionType = ActionType.GAIN

    #: Canal da console.
    channel: int = 0

    #: Parâmetros específicos.
    parameters: dict[str, Any] = field(default_factory=dict)

    #: Contexto da execução.
    context: ActionContext = field(default_factory=ActionContext)

    #: Prioridade da fila.
    priority: int = 0

    #: Ordem dentro do ActionPlan.
    order: int = 0

    #: Permite rollback automático.
    rollback_allowed: bool = False

    #: Gera auditoria.
    audit_enabled: bool = True

    #: Estado atual.
    status: ActionStatus = ActionStatus.PENDING

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida da Action.
        """
        return (
            "Action("
            f"id={self.id!r}, "
            f"plan_id={self.plan_id!r}, "
            f"type={self.type.value!r}, "
            f"channel={self.channel}, "
            f"priority={self.priority}, "
            f"order={self.order}, "
            f"status={self.status.value!r})"
        )

