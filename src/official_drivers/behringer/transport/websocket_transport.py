"""
Audio Copilot

Official Driver Plugin
Behringer

WebSocket transport.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class BehringerWebSocketTransport:
    """
    Responsável pelo transporte WebSocket utilizado para
    comunicação com consoles Behringer.

    Nesta implementação inicial o transporte apenas mantém
    o estado da conexão em memória.
    """

    host: str = ""

    port: int = 10023

    connected: bool = False

    timeout: float = 5.0

    def connect(self) -> None:
        """
        Estabelece a conexão WebSocket.
        """

        self.connected = True

    def disconnect(self) -> None:
        """
        Encerra a conexão WebSocket.
        """

        self.connected = False

    def send(
        self,
        data: bytes,
    ) -> int:
        """
        Envia dados.

        Returns
        -------
        int
            Quantidade de bytes enviados.
        """

        if not self.connected:
            raise RuntimeError(
                "WebSocket transport is not connected."
            )

        return len(data)

    def receive(self) -> bytes:
        """
        Recebe dados.

        Nesta implementação inicial nenhum dado é retornado.
        """

        if not self.connected:
            raise RuntimeError(
                "WebSocket transport is not connected."
            )

        return b""

    @property
    def is_connected(self) -> bool:
        """
        Indica se o transporte está conectado.
        """

        return self.connected
