"""
Audio Copilot

Official Driver Plugin
Soundcraft

Transport Info.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class TransportInfo:
    """
    Representa as informações do transporte de
    comunicação utilizado por uma console
    Soundcraft.

    Nesta primeira implementação a classe apenas
    armazena informações básicas do transporte.
    """

    name: str

    protocol: str

    port: int

    connected: bool = False

    @property
    def is_connected(self) -> bool:
        """
        Indica se o transporte está conectado.
        """
        return self.connected

    @property
    def endpoint(self) -> str:
        """
        Retorna uma representação textual do
        transporte.
        """
        return f"{self.protocol}:{self.port}"

    def connect(self) -> None:
        """
        Marca o transporte como conectado.
        """
        self.connected = True

    def disconnect(self) -> None:
        """
        Marca o transporte como desconectado.
        """
        self.connected = False

    def reset(self) -> None:
        """
        Reinicia o estado do transporte.
        """
        self.connected = False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"protocol='{self.protocol}', "
            f"port={self.port}, "
            f"connected={self.connected})"
        )
