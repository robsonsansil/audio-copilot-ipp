"""
Audio Copilot

Official Driver Plugin
Soundcraft

Connection Info.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ConnectionInfo:
    """
    Representa as informações de conexão de uma
    console Soundcraft.

    Nesta primeira implementação a classe apenas
    armazena informações básicas da conexão.
    """

    address: str

    port: int

    connected: bool = False

    protocol: str = "TCP"

    @property
    def endpoint(self) -> str:
        """
        Retorna o endereço completo da conexão.
        """
        return f"{self.address}:{self.port}"

    @property
    def is_connected(self) -> bool:
        """
        Indica se a conexão está ativa.
        """
        return self.connected

    @property
    def is_disconnected(self) -> bool:
        """
        Indica se a conexão está inativa.
        """
        return not self.connected

    def connect(self) -> None:
        """
        Marca a conexão como ativa.
        """
        self.connected = True

    def disconnect(self) -> None:
        """
        Marca a conexão como inativa.
        """
        self.connected = False

    def reset(self) -> None:
        """
        Reinicia o estado da conexão.
        """
        self.connected = False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"address='{self.address}', "
            f"port={self.port}, "
            f"connected={self.connected}, "
            f"protocol='{self.protocol}')"
        )
