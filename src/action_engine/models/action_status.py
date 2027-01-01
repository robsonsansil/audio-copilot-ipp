"""
Audio Copilot
Action Engine - ActionStatus

M2.1 â€” Models

Define os estados oficiais do ciclo de vida das aÃ§Ãµes executadas pelo
Action Engine.

Este mÃ³dulo contÃ©m exclusivamente a enumeraÃ§Ã£o dos estados de execuÃ§Ã£o.
Nenhuma lÃ³gica de transiÃ§Ã£o entre estados deve ser implementada aqui.
"""

from __future__ import annotations

from enum import Enum


class ActionStatus(str, Enum):
    """
    Estados oficiais de execuÃ§Ã£o de uma Action.

    Cada Action deverÃ¡ possuir exatamente um estado durante seu ciclo
    de vida. As transiÃ§Ãµes entre estados serÃ£o controladas pelos mÃ³dulos
    apropriados do Action Engine (Queue, Executors, Rollback e Action API).

    Fluxo tÃ­pico:

        PENDING
            â†“
        VALIDATING
            â†“
        QUEUED
            â†“
        RUNNING
            â†“
        â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
        â–¼              â–¼             â–¼             â–¼             â–¼
    COMPLETED      FAILED      REJECTED      SKIPPED     ROLLED_BACK

    CANCELLED poderÃ¡ ocorrer antes da execuÃ§Ã£o, quando a Action for
    interrompida pelo sistema ou pelo operador.
    """

    #: AÃ§Ã£o criada, aguardando validaÃ§Ã£o.
    PENDING = "PENDING"

    #: Em processo de validaÃ§Ã£o.
    VALIDATING = "VALIDATING"

    #: Aguardando execuÃ§Ã£o na fila.
    QUEUED = "QUEUED"

    #: Em execuÃ§Ã£o.
    RUNNING = "RUNNING"

    #: Executada com sucesso.
    COMPLETED = "COMPLETED"

    #: Falha durante a execuÃ§Ã£o.
    FAILED = "FAILED"

    #: Rejeitada pelo Driver ou pela Console.
    REJECTED = "REJECTED"

    #: Ignorada antes da execuÃ§Ã£o.
    SKIPPED = "SKIPPED"

    #: AlteraÃ§Ãµes revertidas com sucesso.
    ROLLED_BACK = "ROLLED_BACK"

    #: Cancelada pelo operador ou pelo sistema.
    CANCELLED = "CANCELLED"

    def __str__(self) -> str:
        return self.value

