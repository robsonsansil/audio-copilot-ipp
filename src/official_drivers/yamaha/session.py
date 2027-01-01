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
    Gerencia uma sessão de comunicação com uma console Yamaha.

    Nesta implementação inicial a sessão apenas controla
    seu estado de abertura.

    Futuramente este componente será responsável por:

    - gerenciamento de sessões;
    - autenticação;
    - renovação de sessão;
    - expiração automática;
    - múltiplas sessões;
    - integração com Connection Manager.
    """

    connection: YamahaConnection = field(
        default_factory=YamahaConnection
    )

    _active: bool = False

    def open(self) -> None:
        """
        Abre uma sessão.
        """

        if not self.connection.is_connected():
            self.connection.connect()

        self._active = True

    def close(self) -> None:
        """
        Encerra a sessão.
        """

        self._active = False

    def is_active(self) -> bool:
        """
        Indica se a sessão está ativa.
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
        Retorna a versão do plugin.
        """

        return self.connection.version()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"active={self._active}, "
            f"manufacturer='{self.manufacturer()}')"
        )



