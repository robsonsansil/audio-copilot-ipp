"""
Audio Copilot

Official Driver Plugin
Behringer

Transport client.
"""

from dataclasses import dataclass

from src.official_drivers.behringer.connection.connection_manager import (
    BehringerConnectionManager,
)


@dataclass(slots=True)
class BehringerClient:
    """
    Cliente responsável por enviar e receber dados da console
    Behringer.

    Nesta implementação inicial o cliente apenas valida o
    estado da conexão e simula operações de envio e
    recebimento.
    """

    connection_manager: BehringerConnectionManager

    def send(
        self,
        data: bytes,
    ) -> bool:
        """
        Envia dados para a console.

        Returns
        -------
        bool
            True quando os dados foram aceitos para envio.
        """

        if not self.connection_manager.is_connected():
            return False

        return True

    def receive(self) -> bytes:
        """
        Recebe dados da console.

        Nesta implementação inicial retorna um pacote vazio.
        """

        if not self.connection_manager.is_connected():
            return b""

        return b""

    def request(
        self,
        data: bytes,
    ) -> bytes:
        """
        Executa uma requisição simples.

        Primeiro envia os dados e depois retorna a resposta.
        """

        if not self.send(data):
            return b""

        return self.receive()

    @property
    def connected(self) -> bool:
        """
        Indica se o cliente está conectado.
        """

        return self.connection_manager.is_connected()
