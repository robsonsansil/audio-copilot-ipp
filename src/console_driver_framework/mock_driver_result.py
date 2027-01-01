"""
Audio Copilot

I-110.10 — MockDriverResult

Define o resultado produzido pelas operações relacionadas ao
Mock Driver do Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
Mock Driver Manager durante a utilização do Driver de Referência.

Nesta etapa (I-110.10), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador do
Mock Driver.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class MockDriverResult:
    """
    Resultado de uma operação executada sobre um Mock Driver.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    driver_id:
        Identificador do Mock Driver relacionado ao resultado.
    """

    success: bool
    message: str
    driver_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"driver_id='{self.driver_id}')"
        )
