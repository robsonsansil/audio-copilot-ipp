"""
Audio Copilot

M2.3 — Rollback Exceptions

Define as exceções oficiais utilizadas pelo Rollback Engine.

Este módulo concentra todas as exceções relacionadas ao processo de
restauração de Actions previamente executadas.

Autor: Audio Copilot
"""

from __future__ import annotations


class RollbackError(Exception):
    """
    Exceção base do Rollback Engine.

    Todas as exceções específicas relacionadas ao processo de
    rollback devem herdar desta classe.
    """


class InvalidSnapshotError(RollbackError):
    """
    Exceção lançada quando um Snapshot é inválido,
    inexistente ou incompatível com o processo de rollback.
    """


class RollbackExecutionError(RollbackError):
    """
    Exceção lançada quando ocorre uma falha durante a execução
    de um Rollback.
    """

