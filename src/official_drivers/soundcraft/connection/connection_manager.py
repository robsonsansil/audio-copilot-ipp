"""
Audio Copilot

Official Driver Plugin
Soundcraft

Connection Manager.
"""

from .connection_state import ConnectionState


class ConnectionManager:
    """
    Gerencia o ciclo de vida da conexão com uma
    console Soundcraft.

    Nesta primeira implementação não existe
    comunicação real com a console.
    """

    def __init__(self) -> None:
        self._state = ConnectionState()
        self._address: str | None = None
        self._port: int | None = None

    @property
    def state(self) -> ConnectionState:
        """
        Retorna o estado atual da conexão.
        """
        return self._state

    @property
    def address(self) -> str | None:
        """
        Retorna o endereço da console.
        """
        return self._address

    @property
    def port(self) -> int | None:
        """
        Retorna a porta da conexão.
        """
        return self._port

    @property
    def is_connected(self) -> bool:
        """
        Indica se existe uma conexão ativa.
        """
        return self._state.is_connected

    def connect(self, address: str, port: int) -> None:
        """
        Estabelece uma conexão lógica.
        """
        self._address = address
        self._port = port
        self._state.connect()

    def disconnect(self) -> None:
        """
        Encerra a conexão atual.
        """
        self._address = None
        self._port = None
        self._state.disconnect()

    def reset(self) -> None:
        """
        Reinicia completamente o estado da conexão.
        """
        self.disconnect()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"connected={self.is_connected}, "
            f"address={self.address}, "
            f"port={self.port})"
        )
