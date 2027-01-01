"""
Audio Copilot

M2.5 — AuditResult

Define o resultado do registro de uma auditoria.

Esta classe representa o retorno produzido pelo Audit Engine após
a tentativa de registrar um evento de auditoria.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class AuditResult:
    """
    Resultado do registro de auditoria.

    Attributes
    ----------
    success:
        Indica se o registro foi realizado com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    audit_id:
        Identificador do registro de auditoria criado.
    """

    success: bool
    message: str
    audit_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da auditoria.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"audit_id='{self.audit_id}')"
        )

