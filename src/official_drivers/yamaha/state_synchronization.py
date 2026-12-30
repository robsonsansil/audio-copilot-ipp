"""
Audio Copilot

Official Driver Plugin
Yamaha

State synchronization.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


@dataclass(slots=True)
class YamahaStateSynchronization:
    """
    ResponsÃ¡vel pela sincronizaÃ§Ã£o de estado das consoles Yamaha.

    Nesta implementaÃ§Ã£o inicial, a sincronizaÃ§Ã£o apenas mantÃ©m
    uma referÃªncia ao plugin oficial e fornece uma interface
    Ãºnica para consulta do estado.

    Futuramente este componente serÃ¡ responsÃ¡vel por:

    - sincronizaÃ§Ã£o bidirecional;
    - monitoramento contÃ­nuo da console;
    - atualizaÃ§Ã£o automÃ¡tica de parÃ¢metros;
    - detecÃ§Ã£o de alteraÃ§Ãµes;
    - publicaÃ§Ã£o de eventos;
    - integraÃ§Ã£o com o Audio Copilot Core.
    """

    plugin: YamahaPlugin = field(default_factory=YamahaPlugin)

    _running: bool = False

    def start(self) -> None:
        """
        Inicia a sincronizaÃ§Ã£o.
        """

        self._running = True

    def stop(self) -> None:
        """
        Interrompe a sincronizaÃ§Ã£o.
        """

        self._running = False

    def is_running(self) -> bool:
        """
        Indica se a sincronizaÃ§Ã£o estÃ¡ ativa.
        """

        return self._running

    def manufacturer(self) -> str:
        """
        Retorna o fabricante associado.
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

    def synchronize(self) -> bool:
        """
        Executa uma sincronizaÃ§Ã£o.

        Nesta versÃ£o inicial, apenas informa se o mecanismo
        encontra-se ativo.
        """

        return self.is_running()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"running={self._running}, "
            f"manufacturer='{self.manufacturer()}')"
        )


