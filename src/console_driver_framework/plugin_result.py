"""
Audio Copilot

I-110.2 — PluginResult

Define o resultado produzido pelas operações do Console Driver
Framework relacionadas aos Console Driver Plugins.

Esta classe representa o retorno das operações executadas pelos
plugins, independentemente do fabricante, modelo ou protocolo de
comunicação.

Nesta etapa (I-110.2), o resultado apenas informa se a operação foi
executada com sucesso, uma mensagem descritiva e a identificação do
plugin.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class PluginResult:
    """
    Resultado de uma operação executada por um Console Driver Plugin.

    Attributes
    ----------
    success:
        Indica se a operação foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado da operação.

    plugin_id:
        Identificador do plugin relacionado à operação.
    """

    success: bool
    message: str
    plugin_id: str

    def __repr__(self) -> str:
        """
        Representação textual do resultado da operação.
        """
        return (
            f"{self.__class__.__name__}("
            f"success={self.success}, "
            f"plugin_id='{self.plugin_id}')"
        )

