"""
Audio Copilot

Official Driver Plugin
Yamaha

Session manager.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.connection import (
    YamahaConnection,
)


@dataclass(slots=True)
class YamahaSession:
    """
    Gerencia uma sessÃ£o de comunicaÃ§Ã£o com uma console Yamaha.

    Nesta implementaÃ§Ã£o inicial a sessÃ£o apenas controla
    seu estado de abertura.

    Futuramente este componente serÃ¡ responsÃ¡vel por:

    - gerenciamento de sessÃµes;
    - autenticaÃ§Ã£o;
    - renovaÃ§Ã£o de sessÃ£o;
    - expiraÃ§Ã£o automÃ¡tica;
    - mÃºltiplas sessÃµes;
    - integraÃ§Ã£o com Connection Manager.
    """

    connection: YamahaConnection = field(
        default_factory=YamahaConnection
    )

    _active: bool = False

    def open(self) -> None:
        """
        Abre uma sessÃ£o.
        """

        if not self.connection.is_connected():
            self.connection.connect()

        self._active = True

    def close(self) -> None:
        """
        Encerra a sessÃ£o.
        """

        self._active = False

    def is_active(self) -> bool:
        """
        Indica se a sessÃ£o estÃ¡ ativa.
        """

        return self._active

    def manufacturer(self) -> str:
        """
        Retorna o fabricante.
        """

        return self.connection.manufacturer()

    def plugin_name(self) -> str:
        """
        Retorna o nome do plugin.
        """

        return self.connection.plugin_name()

    def version(self) -> str:
        """
        Retorna a versÃ£o do plugin.
        """

        return self.connection.version()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"active={self._active}, "
            f"manufacturer='{self.manufacturer()}')"
        )


