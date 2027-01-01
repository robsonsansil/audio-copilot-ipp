"""
Audio Copilot

I-110.7 — TransportResult

Define o resultado produzido pelas operações do Transport do
Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
Transport, independentemente do protocolo de comunicação utilizado.

Nesta etapa (I-110.7), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador do
Transport.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class TransportResult:
    """
    Resultado de uma operação executada pelo Transport.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    transport_id:
        Identificador do Transport relacionado ao resultado.
    """

    success: bool
    message: str
    transport_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"transport_id='{self.transport_id}')"
        )
