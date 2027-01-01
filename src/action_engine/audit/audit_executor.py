"""
Audio Copilot

M2.5 — AuditExecutor

Responsável por registrar auditorias utilizando o AuditManager.

Nesta etapa (M2.5), o registro é apenas simulado. O AuditExecutor
delegará a operação ao AuditManager e retornará o resultado do
registro da auditoria.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.audit.audit_entry import AuditEntry
from src.action_engine.audit.audit_manager import AuditManager
from src.action_engine.audit.audit_result import AuditResult


class AuditExecutor:
    """
    Executor responsável pelo registro de auditorias.

    Responsabilidades
    -----------------
    - Receber um AuditEntry.
    - Delegar o registro ao AuditManager.
    - Não validar regras de negócio.
    - Não acessar diretamente sistemas externos.
    """

    def __init__(self, audit_manager: AuditManager) -> None:
        """
        Inicializa o AuditExecutor.

        Args:
            audit_manager:
                Gerenciador responsável pelo registro das auditorias.
        """
        self._audit_manager = audit_manager

    def execute(self, entry: AuditEntry) -> AuditResult:
        """
        Registra uma auditoria.

        Nesta etapa (M2.5), a execução consiste apenas em delegar a
        operação ao AuditManager.

        Args:
            entry:
                Registro de auditoria.

        Returns:
            AuditResult contendo o resultado da operação.
        """
        return self._audit_manager.record(entry)

    def __repr__(self) -> str:
        """
        Representação textual do AuditExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager={self._audit_manager.__class__.__name__})"
        )

