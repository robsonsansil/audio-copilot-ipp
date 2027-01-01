"""
Audio Copilot

Official Driver Plugin
Behringer

Transport information model.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class TransportInfo:
    """
    Representa as informações do transporte de comunicação
    utilizado pelo Driver Oficial Behringer.

    Esta classe descreve o protocolo de transporte atualmente
    utilizado para comunicação com a console, bem como seus
    principais parâmetros operacionais.
    """

    protocol: str = "TCP"

    host: str = ""

    port: int = 10023

    timeout: float = 5.0

    connected: bool = False

    encrypted: bool = False

    persistent: bool = True

    supports_broadcast: bool = False

    supports_multicast: bool = False

    supports_keep_alive: bool = True

    def endpoint(self) -> str:
        """
        Retorna o endpoint utilizado pelo transporte.
        """

        return f"{self.host}:{self.port}"

    def is_connected(self) -> bool:
        """
        Indica se o transporte está conectado.
        """

        return self.connected

    def uses_encryption(self) -> bool:
        """
        Indica se o transporte utiliza criptografia.
        """

        return self.encrypted

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"protocol='{self.protocol}', "
            f"endpoint='{self.endpoint()}', "
            f"connected={self.connected})"
        )
