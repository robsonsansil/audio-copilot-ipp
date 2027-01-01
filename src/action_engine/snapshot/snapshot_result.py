"""
Audio Copilot

M2.4 — SnapshotResult

Define o resultado da criação de um Snapshot.

Esta classe representa o retorno produzido pelo Snapshot Engine após
a tentativa de capturar o estado atual da console ou de um recurso.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class SnapshotResult:
    """
    Resultado da criação de um Snapshot.

    Attributes
    ----------
    success:
        Indica se o Snapshot foi criado com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    snapshot_id:
        Identificador do Snapshot criado.
    """

    success: bool
    message: str
    snapshot_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado do Snapshot.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"snapshot_id='{self.snapshot_id}')"
        )

