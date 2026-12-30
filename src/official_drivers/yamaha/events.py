"""
Audio Copilot

Official Driver Plugin
Yamaha

Event manager.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


@dataclass(slots=True)
class YamahaEvents:
    """
    Gerenciador de eventos do Official Driver Plugin da Yamaha.

    Nesta implementaÃ§Ã£o inicial o gerenciador apenas mantÃ©m
    seu estado de inicializaÃ§Ã£o.

    Futuramente este componente serÃ¡ responsÃ¡vel por:

    - publicaÃ§Ã£o de eventos;
    - assinatura de eventos;
    - cancelamento de inscriÃ§Ãµes;
    - distribuiÃ§Ã£o de eventos;
    - processamento assÃ­ncrono;
    - integraÃ§Ã£o com o Event Engine do Audio Copilot.
    """

    plugin: YamahaPlugin = field(
        default_factory=YamahaPlugin
    )

    _running: bool = False

    def start(self) -> None:
        """
        Inicia o gerenciador de eventos.
        """

        self._running = True

    def stop(self) -> None:
        """
        Encerra o gerenciador de eventos.
        """

        self._running = False

    def is_running(self) -> bool:
        """
        Indica se o gerenciador estÃ¡ em execuÃ§Ã£o.
        """

        return self._running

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
            f"running={self._running}, "
            f"manufacturer='{self.manufacturer()}')"
        )


