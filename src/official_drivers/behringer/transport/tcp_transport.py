"""
Audio Copilot

Official Driver Plugin
Behringer

TCP transport.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class BehringerTCPTransport:
    """
    Responsável pelo transporte TCP utilizado para comunicação
    com consoles Behringer.
    """

    host: str = ""

    port: int = 10023

    connected: bool = False

    timeout: float = 5.0

    def connect(self) -> None:
        """
        Estabelece a conexão TCP.
        """

        self.connected = True

    def disconnect(self) -> None:
        """
        Encerra a conexão TCP.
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
            raise RuntimeError("TCP transport is not connected.")

        return len(data)

    def receive(self) -> bytes:
        """
        Recebe dados.

        Nesta implementação inicial nenhum dado é retornado.
        """

        if not self.connected:
            raise RuntimeError("TCP transport is not connected.")

        return b""

    @property
    def is_connected(self) -> bool:
        """
        Indica se o transporte está conectado.
        """

        return self.connected
