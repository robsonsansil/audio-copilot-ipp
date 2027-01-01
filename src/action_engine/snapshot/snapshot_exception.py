"""
Audio Copilot

M2.4 — Snapshot Exceptions

Define as exceções oficiais utilizadas pelo Snapshot Engine.

Este módulo concentra todas as exceções relacionadas ao processo de
criação e gerenciamento de Snapshots.

Autor: Audio Copilot
"""

from __future__ import annotations


class SnapshotError(Exception):
    """
    Exceção base do Snapshot Engine.

    Todas as exceções específicas relacionadas ao processo de
    Snapshot devem herdar desta classe.
    """


class InvalidStateError(SnapshotError):
    """
    Exceção lançada quando o estado fornecido para criação
    do Snapshot é inválido ou inexistente.
    """


class SnapshotCreationError(SnapshotError):
    """
    Exceção lançada quando ocorre uma falha durante a criação
    de um Snapshot.
    """

