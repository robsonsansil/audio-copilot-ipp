"""
Audio Copilot

I-110.8 — CapabilityResult

Define o resultado produzido pelas operações relacionadas às
Capabilities do Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
Capability Manager, independentemente do fabricante, modelo ou
protocolo suportado pelo Plugin.

Nesta etapa (I-110.8), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador da
Capability.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class CapabilityResult:
    """
    Resultado de uma operação executada sobre uma Capability.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    capability_id:
        Identificador da Capability relacionada ao resultado.
    """

    success: bool
    message: str
    capability_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"capability_id='{self.capability_id}')"
        )
