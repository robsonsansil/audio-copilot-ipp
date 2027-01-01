"""
Audio Copilot

I-110.3 — RegistryResult

Define o resultado produzido pelas operações do Plugin Registry do
Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
Registry, independentemente do fabricante, modelo ou protocolo de
comunicação do Plugin registrado.

Nesta etapa (I-110.3), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador do
registro.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class RegistryResult:
    """
    Resultado de uma operação executada pelo Plugin Registry.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    registry_id:
        Identificador do registro relacionado à operação.
    """

    success: bool
    message: str
    registry_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"registry_id='{self.registry_id}')"
        )

