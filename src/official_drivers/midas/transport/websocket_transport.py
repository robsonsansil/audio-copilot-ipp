"""
Audio Copilot

Official Driver Plugin
Midas

WebSocket transport.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.transport_info import (
    TransportInfo,
)


@dataclass(slots=True)
class MidasWebSocketTransport:
    """
    Implementa o transporte WebSocket utilizado pelo Driver
    Oficial Midas.

    Nesta implementação inicial o transporte mantém apenas o
    estado lógico da conexão. Futuramente será integrado ao
    Console Driver Framework para comunicação em tempo real
    com consoles que suportem WebSocket.
    """

    transport: TransportInfo

    def connect(self) -> None:
        """
        Estabelece a conexão WebSocket.
        """

        self.transport.connected = True

    def disconnect(self) -> None:
        """
        Encerra a conexão WebSocket.
        """

        self.transport.connected = False

    def send(
        self,
        data: bytes,
    ) -> int:
        """
        Simula o envio de dados via WebSocket.

        Retorna a quantidade de bytes enviados.
        """

        if not self.transport.connected:
            return 0

        return len(data)

    def receive(self) -> bytes:
        """
        Simula o recebimento de dados via WebSocket.

        Nesta implementação inicial nenhum dado é recebido.
        """

        if not self.transport.connected:
            return b""

        return b""

    @property
    def is_connected(self) -> bool:
        """
        Indica se o transporte está conectado.
        """

        return self.transport.connected

    @property
    def endpoint(self) -> str:
        """
        Retorna o endpoint utilizado pelo transporte.
        """

        return self.transport.endpoint()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"endpoint='{self.endpoint}', "
            f"connected={self.transport.connected})"
        )
