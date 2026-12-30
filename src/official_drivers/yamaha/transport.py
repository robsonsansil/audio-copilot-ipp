"""
Audio Copilot

Official Driver Plugin
Yamaha

Transport layer.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.connection import (
    YamahaConnection,
)


@dataclass(slots=True)
class YamahaTransport:
    """
    Camada de transporte do Official Driver Plugin da Yamaha.

    Nesta implementaÃ§Ã£o inicial a camada de transporte apenas
    controla seu estado de inicializaÃ§Ã£o.

    Futuramente este componente serÃ¡ responsÃ¡vel por:

    - comunicaÃ§Ã£o TCP;
    - comunicaÃ§Ã£o UDP;
    - envio de pacotes;
    - recebimento de pacotes;
    - controle de timeout;
    - filas de transmissÃ£o;
    - integraÃ§Ã£o com o protocolo oficial Yamaha.
    """

    connection: YamahaConnection = field(
        default_factory=YamahaConnection
    )

    _running: bool = False

    def start(self) -> None:
        """
        Inicializa a camada de transporte.
        """

        if not self.connection.is_connected():
            self.connection.connect()

        self._running = True

    def stop(self) -> None:
        """
        Finaliza a camada de transporte.
        """

        self._running = False

    def is_running(self) -> bool:
        """
        Indica se a camada de transporte estÃ¡ ativa.
        """

        return self._running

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
            f"running={self._running}, "
            f"manufacturer='{self.manufacturer()}')"
        )


