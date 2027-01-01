"""
Audio Copilot

M2.5 — Audit Exceptions

Define as exceções oficiais utilizadas pelo Audit Engine.

Este módulo concentra todas as exceções relacionadas ao processo de
registro e gerenciamento de auditorias.

Autor: Audio Copilot
"""

from __future__ import annotations


class AuditError(Exception):
    """
    Exceção base do Audit Engine.

    Todas as exceções específicas relacionadas ao processo de
    auditoria devem herdar desta classe.
    """


class InvalidAuditEntryError(AuditError):
    """
    Exceção lançada quando o registro de auditoria informado é
    inválido ou inexistente.
    """


class AuditRegistrationError(AuditError):
    """
    Exceção lançada quando ocorre uma falha durante o registro
    de uma auditoria.
    """

