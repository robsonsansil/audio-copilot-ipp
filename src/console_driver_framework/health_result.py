"""
Audio Copilot

I-110.9 — HealthResult

Define o resultado produzido pelas operações relacionadas ao Health
do Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
Health Manager, independentemente do fabricante, modelo ou
protocolo suportado pelo Plugin.

Nesta etapa (I-110.9), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador do
Health.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class HealthResult:
    """
    Resultado de uma operação executada sobre um Health.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    health_id:
        Identificador do Health relacionado ao resultado.
    """

    success: bool
    message: str
    health_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"health_id='{self.health_id}')"
        )
