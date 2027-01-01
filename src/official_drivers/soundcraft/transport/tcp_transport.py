"""
Audio Copilot

Official Driver Plugin
Soundcraft

TCP Transport.
"""

from .session import Session


class TCPTransport:
    """
    Transporte TCP utilizado pelo Plugin Oficial
    da Soundcraft.

    Nesta primeira implementação nenhuma conexão
    TCP real é estabelecida. A classe apenas
    controla o estado lógico do transporte.
    """

    DEFAULT_PORT = 0

    def __init__(self, port: int = DEFAULT_PORT) -> None:
        self._port = port
        self._connected = False
        self._session = Session()

    @property
    def port(self) -> int:
        """
        Retorna a porta TCP utilizada.
        """
        return self._port

    @property
    def connected(self) -> bool:
        """
        Indica se existe uma conexão TCP ativa.
        """
        return self._connected

    @property
    def session(self) -> Session:
        """
        Retorna a sessão atual.
        """
        return self._session

    def connect(self) -> None:
        """
        Estabelece uma conexão lógica.
        """
        self._connected = True
        self._session.start()

    def disconnect(self) -> None:
        """
        Encerra a conexão lógica.
        """
        self._connected = False
        self._session.stop()

    def send(self, data: bytes) -> bool:
        """
        Simula o envio de dados.

        Returns
        -------
        bool
            True se houver conexão ativa.
        """
        if not self.connected:
            return False

        _ = data
        return True

    def receive(self) -> bytes:
        """
        Simula o recebimento de dados.

        Returns
        -------
        bytes
            Sempre retorna bytes vazios nesta
            implementação inicial.
        """
        if not self.connected:
            return b""

        return b""

    def reset(self) -> None:
        """
        Reinicia completamente o transporte.
        """
        self.disconnect()
        self._session.reset()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"port={self.port}, "
            f"connected={self.connected})"
        )
