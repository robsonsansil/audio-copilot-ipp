"""
Audio Copilot IPP
M2.5 — Auditoria

Arquivo:
    audit_exception.py

Responsabilidade:
    Define as exceções oficiais do mecanismo de Auditoria.

Este módulo não implementa regras de negócio.
Ele apenas fornece exceções específicas para o subsistema de auditoria.
"""

from __future__ import annotations


class AuditError(Exception):
    """
    Exceção base do mecanismo de Auditoria.

    Todas as exceções relacionadas ao subsistema de auditoria
    deverão herdar desta classe.
    """

    pass