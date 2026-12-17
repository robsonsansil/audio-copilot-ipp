"""
Audio Copilot IPP
M2.4 — Rollback

Exceções oficiais do mecanismo de Rollback.
"""

from __future__ import annotations


class RollbackError(Exception):
    """
    Exceção base do módulo de Rollback.

    Esta exceção representa qualquer falha ocorrida durante o
    processo de restauração de um estado previamente armazenado.
    """

    pass


class InvalidSnapshotError(RollbackError):
    """
    Exceção lançada quando um Snapshot é inválido,
    inexistente ou incompatível com o processo de rollback.
    """

    pass