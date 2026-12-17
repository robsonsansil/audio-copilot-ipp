"""
Audio Copilot IPP
Action Engine - Audit

M2.5 — Audit Manager

Responsável pelo gerenciamento oficial do histórico de auditoria.

Responsabilidades
-----------------
- registrar auditorias;
- armazenar histórico;
- disponibilizar histórico;
- limpar histórico;
- informar quantidade de registros;
- preservar integralmente os objetos registrados.

Esta classe não executa Actions, não realiza validações,
não cria Snapshots e não executa Rollback.
"""

from __future__ import annotations

from .audit_entry import AuditEntry
from .audit_exception import AuditError


class AuditManager:
    """
    API pública oficial da Auditoria.
    """

    def __init__(self) -> None:
        self._entries: list[AuditEntry] = []

    def record(self, entry: AuditEntry) -> None:
        """
        Registra uma nova auditoria.

        Parameters
        ----------
        entry
            Registro de auditoria.

        Raises
        ------
        AuditError
            Caso o objeto informado não seja um AuditEntry.
        """

        if not isinstance(entry, AuditEntry):
            raise AuditError("entry must be an AuditEntry.")

        self._entries.append(entry)

    def history(self) -> list[AuditEntry]:
        """
        Retorna o histórico completo de auditorias.

        Returns
        -------
        list[AuditEntry]
            Lista contendo todas as auditorias registradas,
            preservando a ordem de inserção.
        """

        return list(self._entries)

    def clear(self) -> None:
        """
        Remove todo o histórico de auditoria.
        """

        self._entries.clear()

    def size(self) -> int:
        """
        Retorna a quantidade de auditorias registradas.
        """

        return len(self._entries)

    def __repr__(self) -> str:
        return f"AuditManager(size={self.size()})"