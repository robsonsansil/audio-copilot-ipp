"""
Audio Copilot

Official Driver Plugin
Yamaha

Connection manager.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


@dataclass(slots=True)
class YamahaConnection:
    """
    Gerencia a conexão com consoles Yamaha.

    Nesta implementação inicial a conexão apenas mantém
    o estado conectado/desconectado.

    Futuramente este componente será responsável por:

    - conexão TCP/UDP;
    - autenticação;
    - reconexão automática;
    - monitoramento da conexão;
    - timeout;
    - failover;
    - integração com o Transport Layer.
    """

    plugin: YamahaPlugin = field(default_factory=YamahaPlugin)

    _connected: bool = False

    def connect(self) -> None:
        """
        Estabelece uma conexão.
        """

        self._connected = True

    def disconnect(self) -> None:
        """
        Encerra a conexão.
        """

        self._connected = False

    def is_connected(self) -> bool:
        """
        Indica se existe uma conexão ativa.
        """

        return self._connected

    def manufacturer(self) -> str:
        """
        Retorna o fabricante.
        """

        return self.plugin.manufacturer

    def plugin_name(self) -> str:
        """
        Retorna o nome do plugin.
        """

        return self.plugin.name

    def version(self) -> str:
        """
        Retorna a versão do plugin.
        """

        return self.plugin.version

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"connected={self._connected}, "
            f"manufacturer='{self.manufacturer()}')"
        )



