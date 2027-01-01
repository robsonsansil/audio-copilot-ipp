"""
Audio Copilot

I-110.6 — DiscoveryResult

Define o resultado produzido pelas operações do Discovery do
Console Driver Framework.

Esta classe representa o retorno das operações executadas pelo
Discovery, independentemente do protocolo utilizado para localizar
consoles digitais.

Nesta etapa (I-110.6), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e o identificador da
operação de Discovery.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class DiscoveryResult:
    """
    Resultado de uma operação executada pelo Discovery.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    discovery_id:
        Identificador da operação de Discovery relacionada ao
        resultado.
    """

    success: bool
    message: str
    discovery_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"discovery_id='{self.discovery_id}')"
        )

