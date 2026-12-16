"""
Audio Copilot IPP
Action Engine - ActionStatus

M2.1 — Models

Define os estados oficiais de execução das ações do Action Engine.

Este módulo contém exclusivamente a enumeração oficial dos estados de
execução. Nenhuma lógica de transição de estados deve ser implementada
aqui.
"""

from __future__ import annotations

from enum import Enum


class ActionStatus(str, Enum):
    """
    Estados oficiais de execução de uma Action.

    Cada ação deverá possuir exatamente um estado durante seu ciclo de
    vida. As transições entre estados serão controladas pelos módulos
    apropriados do Action Engine (Queue, Executors, Rollback e Action API).
    """

    PENDING = "PENDING"
    VALIDATING = "VALIDATING"
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    ROLLED_BACK = "ROLLED_BACK"
    CANCELLED = "CANCELLED"

    def __str__(self) -> str:
        return self.value