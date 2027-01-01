"""
Audio Copilot

M2.3 — RollbackResult

Define o resultado da execução de um Rollback.

Esta classe representa o retorno produzido pelo Rollback Engine após
a tentativa de desfazer uma Action previamente executada.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class RollbackResult:
    """
    Resultado da execução de um Rollback.

    Attributes
    ----------
    success:
        Indica se o rollback foi executado com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    executor:
        Nome da classe responsável pela execução do rollback.
    """

    success: bool
    message: str
    executor: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado do rollback.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"executor='{self.executor}')"
        )

