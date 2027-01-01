"""
Audio Copilot

Official Driver Plugin
Midas

OSC protocol.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasOscProtocol:
    """
    Representa o protocolo OSC (Open Sound Control)
    utilizado pelas consoles Midas.

    Nesta implementação inicial a classe descreve apenas os
    parâmetros básicos do protocolo. Futuramente será
    integrada ao mecanismo responsável pela codificação,
    decodificação e transmissão das mensagens OSC utilizadas
    pelo Driver Oficial Midas.
    """

    name: str = "Open Sound Control"

    version: str = "1.0"

    transport: str = "UDP"

    port: int = 10023

    encoding: str = "UTF-8"

    enabled: bool = True

    supports_bundles: bool = True

    supports_typetags: bool = True

    def endpoint(self) -> str:
        """
        Retorna o endpoint padrão do protocolo.
        """

        return f"{self.transport}:{self.port}"

    def is_enabled(self) -> bool:
        """
        Indica se o protocolo está habilitado.
        """

        return self.enabled

    def supports_bundle_messages(self) -> bool:
        """
        Indica se o protocolo suporta OSC Bundles.
        """

        return self.supports_bundles

    def supports_type_tags(self) -> bool:
        """
        Indica se o protocolo suporta OSC Type Tags.
        """

        return self.supports_typetags

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"transport='{self.transport}', "
            f"port={self.port}, "
            f"enabled={self.enabled})"
        )
