"""
Audio Copilot

Official Driver Plugin
Midas

UDP transport.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.transport_info import (
    TransportInfo,
)


@dataclass(slots=True)
class MidasUdpTransport:
    """
    Implementa o transporte UDP utilizado pelo Driver Oficial
    Midas.

    Nesta implementação inicial o transporte controla apenas
    o estado lógico da comunicação. Futuramente será integrado
    ao mecanismo de descoberta e troca de mensagens UDP das
    consoles Midas.
    """

    transport: TransportInfo

    def connect(self) -> None:
        """
        Inicializa o transporte UDP.
        """

        self.transport.connected = True

    def disconnect(self) -> None:
        """
        Finaliza o transporte UDP.
        """

        self.transport.connected = False

    def send(
        self,
        data: bytes,
    ) -> int:
        """
        Simula o envio de um datagrama UDP.

        Retorna a quantidade de bytes enviados.
        """

        if not self.transport.connected:
            return 0

        return len(data)

    def receive(self) -> bytes:
        """
        Simula o recebimento de um datagrama UDP.
        """

        if not self.transport.connected:
            return b""

        return b""

    @property
    def is_connected(self) -> bool:
        """
        Indica se o transporte está ativo.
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
