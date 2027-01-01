"""
Audio Copilot
Action Engine - Queue Exceptions

M2.3 — Queue

Define as exceções oficiais utilizadas pelo Action Queue.

Este módulo contém exclusivamente as exceções relacionadas ao
gerenciamento da fila de execução.

Nenhuma lógica de negócio deverá ser implementada neste módulo.
"""

from __future__ import annotations


class QueueError(Exception):
    """
    Exceção base da Queue.

    Todas as exceções específicas do Action Queue deverão herdar
    desta classe.
    """


class QueueEmptyError(QueueError):
    """
    Exceção lançada quando uma operação exige uma Action disponível,
    mas a fila encontra-se vazia.
    """

