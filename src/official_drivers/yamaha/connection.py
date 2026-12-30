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
    Gerencia a conexÃ£o com consoles Yamaha.

    Nesta implementaÃ§Ã£o inicial a conexÃ£o apenas mantÃ©m
    o estado conectado/desconectado.

    Futuramente este componente serÃ¡ responsÃ¡vel por:

    - conexÃ£o TCP/UDP;
    - autenticaÃ§Ã£o;
    - reconexÃ£o automÃ¡tica;
    - monitoramento da conexÃ£o;
    - timeout;
    - failover;
    - integraÃ§Ã£o com o Transport Layer.
    """

    plugin: YamahaPlugin = field(default_factory=YamahaPlugin)

    _connected: bool = False

    def connect(self) -> None:
        """
        Estabelece uma conexÃ£o.
        """

        self._connected = True

    def disconnect(self) -> None:
        """
        Encerra a conexÃ£o.
        """

        self._connected = False

    def is_connected(self) -> bool:
        """
        Indica se existe uma conexÃ£o ativa.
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
        Retorna a versÃ£o do plugin.
        """

        return self.plugin.version

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"connected={self._connected}, "
            f"manufacturer='{self.manufacturer()}')"
        )


