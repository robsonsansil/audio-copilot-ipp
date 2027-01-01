"""
Audio Copilot

Official Driver Plugin
Soundcraft

Client.
"""

from ..connection.connection_manager import ConnectionManager


class Client:
    """
    Cliente responsável por realizar a comunicação
    com uma console Soundcraft.

    Nesta primeira implementação nenhuma comunicação
    de rede é realizada. O Client apenas gerencia
    o ConnectionManager.
    """

    def __init__(self) -> None:
        self._connection = ConnectionManager()

    @property
    def connection(self) -> ConnectionManager:
        """
        Retorna o gerenciador de conexão.
        """
        return self._connection

    @property
    def is_connected(self) -> bool:
        """
        Indica se existe uma conexão ativa.
        """
        return self._connection.is_connected

    def connect(self, address: str, port: int) -> None:
        """
        Estabelece uma conexão lógica com a console.
        """
        self._connection.connect(address, port)

    def disconnect(self) -> None:
        """
        Encerra a conexão atual.
        """
        self._connection.disconnect()

    def send(self, command: str) -> bool:
        """
        Envia um comando para a console.

        Nesta primeira implementação o comando não é
        transmitido. Apenas verifica se existe conexão.

        Parameters
        ----------
        command:
            Comando a ser enviado.

        Returns
        -------
        bool
            True se houver conexão ativa.
        """
        if not self.is_connected:
            return False

        _ = command
        return True

    def receive(self) -> str | None:
        """
        Recebe uma resposta da console.

        Nesta primeira implementação nenhuma resposta
        é recebida.

        Returns
        -------
        str | None
            Sempre None.
        """
        if not self.is_connected:
            return None

        return None

    def reset(self) -> None:
        """
        Reinicia completamente o cliente.
        """
        self.disconnect()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"connected={self.is_connected})"
        )
