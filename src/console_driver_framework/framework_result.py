"""
Audio Copilot

I-110.1 — FrameworkResult

Define o resultado produzido pelo Framework Core.

Esta classe representa o retorno das operações executadas pelo
Console Driver Framework.

Nesta etapa (I-110.1), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador do
Framework.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class FrameworkResult:
    """
    Resultado de uma operação do Console Driver Framework.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    framework_id:
        Identificador do Framework relacionado à operação.
    """

    success: bool
    message: str
    framework_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"framework_id='{self.framework_id}')"
        )

