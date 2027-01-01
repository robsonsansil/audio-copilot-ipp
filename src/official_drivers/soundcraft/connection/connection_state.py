"""
Audio Copilot

Official Driver Plugin
Soundcraft

Connection State.
"""

from enum import Enum, auto


class ConnectionStatus(Enum):
    """
    Estados possíveis de uma conexão com a console.
    """

    DISCONNECTED = auto()
    CONNECTING = auto()
    CONNECTED = auto()
    DISCONNECTING = auto()
    RECONNECTING = auto()


class ConnectionState:
    """
    Representa o estado atual da conexão com uma
    console Soundcraft.

    Nesta primeira implementação apenas o estado
    lógico da conexão é controlado.
    """

    def __init__(self) -> None:
        self._status = ConnectionStatus.DISCONNECTED

    @property
    def status(self) -> ConnectionStatus:
        """
        Retorna o estado atual da conexão.
        """
        return self._status

    @property
    def is_connected(self) -> bool:
        """
        Indica se a conexão está estabelecida.
        """
        return self._status is ConnectionStatus.CONNECTED

    @property
    def is_disconnected(self) -> bool:
        """
        Indica se a conexão está encerrada.
        """
        return self._status is ConnectionStatus.DISCONNECTED

    @property
    def is_connecting(self) -> bool:
        """
        Indica se a conexão está sendo estabelecida.
        """
        return self._status is ConnectionStatus.CONNECTING

    @property
    def is_disconnecting(self) -> bool:
        """
        Indica se a conexão está sendo encerrada.
        """
        return self._status is ConnectionStatus.DISCONNECTING

    @property
    def is_reconnecting(self) -> bool:
        """
        Indica se a conexão está sendo restabelecida.
        """
        return self._status is ConnectionStatus.RECONNECTING

    def connect(self) -> None:
        """
        Marca a conexão como estabelecida.
        """
        self._status = ConnectionStatus.CONNECTED

    def disconnect(self) -> None:
        """
        Marca a conexão como encerrada.
        """
        self._status = ConnectionStatus.DISCONNECTED

    def start_connecting(self) -> None:
        """
        Marca o início de uma conexão.
        """
        self._status = ConnectionStatus.CONNECTING

    def start_disconnecting(self) -> None:
        """
        Marca o início da desconexão.
        """
        self._status = ConnectionStatus.DISCONNECTING

    def reconnect(self) -> None:
        """
        Marca a conexão como em reconexão.
        """
        self._status = ConnectionStatus.RECONNECTING

    def reset(self) -> None:
        """
        Reinicia o estado da conexão.
        """
        self.disconnect()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(status={self.status.name})"
        )
