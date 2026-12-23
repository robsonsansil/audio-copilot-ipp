"""
Audio Copilot IPP
Action Engine - ActionStatus

M2.1 — Models

Define os estados oficiais do ciclo de vida das ações executadas pelo
Action Engine.

Este módulo contém exclusivamente a enumeração dos estados de execução.
Nenhuma lógica de transição entre estados deve ser implementada aqui.
"""

from __future__ import annotations

from enum import Enum


class ActionStatus(str, Enum):
    """
    Estados oficiais de execução de uma Action.

    Cada Action deverá possuir exatamente um estado durante seu ciclo
    de vida. As transições entre estados serão controladas pelos módulos
    apropriados do Action Engine (Queue, Executors, Rollback e Action API).

    Fluxo típico:

        PENDING
            ↓
        VALIDATING
            ↓
        QUEUED
            ↓
        RUNNING
            ↓
        ┌──────────────┬─────────────┬─────────────┬────────────┬─────────────┐
        ▼              ▼             ▼             ▼             ▼
    COMPLETED      FAILED      REJECTED      SKIPPED     ROLLED_BACK

    CANCELLED poderá ocorrer antes da execução, quando a Action for
    interrompida pelo sistema ou pelo operador.
    """

    #: Ação criada, aguardando validação.
    PENDING = "PENDING"

    #: Em processo de validação.
    VALIDATING = "VALIDATING"

    #: Aguardando execução na fila.
    QUEUED = "QUEUED"

    #: Em execução.
    RUNNING = "RUNNING"

    #: Executada com sucesso.
    COMPLETED = "COMPLETED"

    #: Falha durante a execução.
    FAILED = "FAILED"

    #: Rejeitada pelo Driver ou pela Console.
    REJECTED = "REJECTED"

    #: Ignorada antes da execução.
    SKIPPED = "SKIPPED"

    #: Alterações revertidas com sucesso.
    ROLLED_BACK = "ROLLED_BACK"

    #: Cancelada pelo operador ou pelo sistema.
    CANCELLED = "CANCELLED"

    def __str__(self) -> str:
        return self.value