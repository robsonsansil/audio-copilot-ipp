"""
Audio Copilot

I-110.5 — ConnectionResult

Define o resultado produzido pelas operações do Connection Manager
do Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
gerenciador de conexões, independentemente do protocolo de
comunicação utilizado.

Nesta etapa (I-110.5), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador da
conexão.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ConnectionResult:
    """
    Resultado de uma operação executada pelo Connection Manager.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    connection_id:
        Identificador da conexão relacionada à operação.
    """

    success: bool
    message: str
    connection_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"connection_id='{self.connection_id}')"
        )

