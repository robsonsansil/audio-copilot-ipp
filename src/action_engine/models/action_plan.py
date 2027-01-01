"""
Audio Copilot
Action Engine - ActionPlan

M2.1 — Models

Representa um plano de execução produzido pelo Decision Engine.

O ActionPlan agrupa uma ou mais Actions que deverão ser executadas
exatamente na ordem definida durante o processo de tomada de decisão.

Este modelo contém exclusivamente os dados necessários para descrever
um plano de execução.

Nenhuma lógica de validação, execução, rollback ou comunicação com a
console deverá ser implementada neste módulo.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

from src.action_engine.models.action import Action


@dataclass(frozen=True, slots=True)
class ActionPlan:
    """
    Representa um plano de execução do Action Engine.

    O ActionPlan é produzido pelo Decision Engine após a análise das
    evidências coletadas pela plataforma.

    Após sua criação, o plano será encaminhado ao Safety Engine para
    validação e, somente quando aprovado, seguirá para execução pelo
    Action Engine.

    Fluxo arquitetural:

        Evidence
            ↓
        Decision Engine
            ↓
        Decision
            ↓
        ActionPlan
            ↓
        Safety Engine
            ↓
        SafetyResult
            ↓
        Action Engine
            ↓
        ExecutionResult

    Attributes
    ----------
    id:
        Identificador único do ActionPlan.

    decision_id:
        Identificador da Decision que originou este plano.

    actions:
        Lista ordenada de Actions.

    priority:
        Prioridade geral do plano.

    created_at:
        Data e hora da criação.

    description:
        Descrição resumida do plano.

    author:
        Origem responsável pela criação do plano.

    audit_enabled:
        Indica se a execução deverá ser registrada em auditoria.
    """

    #: Identificador único do plano.
    id: str = field(default_factory=lambda: str(uuid4()))

    #: Decision que originou este plano.
    decision_id: str | None = None

    #: Lista ordenada de Actions.
    actions: tuple[Action, ...] = field(default_factory=tuple)

    #: Prioridade do plano.
    priority: int = 0

    #: Data de criação.
    created_at: datetime = field(default_factory=datetime.now)

    #: Descrição resumida.
    description: str = ""

    #: Origem do plano.
    author: str = "Decision Engine"

    #: Gera auditoria.
    audit_enabled: bool = True

    @property
    def total_actions(self) -> int:
        """
        Retorna a quantidade de Actions do plano.
        """
        return len(self.actions)

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do ActionPlan.
        """
        return (
            "ActionPlan("
            f"id={self.id!r}, "
            f"decision_id={self.decision_id!r}, "
            f"actions={len(self.actions)}, "
            f"priority={self.priority}, "
            f"author={self.author!r})"
        )

