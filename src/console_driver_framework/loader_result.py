"""
Audio Copilot

I-110.4 — LoaderResult

Define o resultado produzido pelas operações do Plugin Loader do
Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
Loader, independentemente do fabricante, modelo ou protocolo de
comunicação do Plugin carregado.

Nesta etapa (I-110.4), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador do
Loader.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class LoaderResult:
    """
    Resultado de uma operação executada pelo Plugin Loader.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    loader_id:
        Identificador do Loader relacionado à operação.
    """

    success: bool
    message: str
    loader_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"loader_id='{self.loader_id}')"
        )

