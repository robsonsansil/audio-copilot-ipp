"""
Audio Copilot

M2.5 — AuditManager

Responsável por gerenciar o registro de auditorias.

Nesta etapa (M2.5), o gerenciamento é realizado apenas em memória.
Não há persistência em disco nem integração com sistemas externos.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.audit.audit_entry import AuditEntry
from src.action_engine.audit.audit_exception import (
    InvalidAuditEntryError,
)
from src.action_engine.audit.audit_result import AuditResult


class AuditManager:
    """
    Gerenciador responsável pelo ciclo de vida das auditorias.

    Responsabilidades
    -----------------
    - Validar o registro recebido.
    - Simular o armazenamento da auditoria.
    - Não acessar diretamente banco de dados.
    - Não executar regras de negócio.
    """

    def record(self, entry: AuditEntry) -> AuditResult:
        """
        Registra uma auditoria.

        Nesta etapa (M2.5), nenhuma persistência é realizada.
        O registro da auditoria é apenas simulado.

        Args:
            entry:
                Registro de auditoria.

        Returns:
            AuditResult indicando o resultado da operação.

        Raises:
            InvalidAuditEntryError:
                Caso o registro informado seja inexistente.
        """
        if entry is None:
            raise InvalidAuditEntryError(
                "Audit entry cannot be None."
            )

        return AuditResult(
            success=True,
            message="Audit registered successfully.",
            audit_id="audit-001",
        )

    def __repr__(self) -> str:
        """
        Representação textual do AuditManager.
        """
        return f"{self.__class__.__name__}()"

