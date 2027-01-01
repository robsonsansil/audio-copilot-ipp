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
    Responsável pela sincronização de estado das consoles Yamaha.

    Nesta implementação inicial, a sincronização apenas mantém
    uma referência ao plugin oficial e fornece uma interface
    única para consulta do estado.

    Futuramente este componente será responsável por:

    - sincronização bidirecional;
    - monitoramento contínuo da console;
    - atualização automática de parâmetros;
    - detecção de alterações;
    - publicação de eventos;
    - integração com o Audio Copilot Core.
    """

    plugin: YamahaPlugin = field(default_factory=YamahaPlugin)

    _running: bool = False

    def start(self) -> None:
        """
        Inicia a sincronização.
        """

        self._running = True

    def stop(self) -> None:
        """
        Interrompe a sincronização.
        """

        self._running = False

    def is_running(self) -> bool:
        """
        Indica se a sincronização está ativa.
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
        Retorna a versão do plugin.
        """

        return self.plugin.version

    def synchronize(self) -> bool:
        """
        Executa uma sincronização.

        Nesta versão inicial, apenas informa se o mecanismo
        encontra-se ativo.
        """

        return self.is_running()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"running={self._running}, "
            f"manufacturer='{self.manufacturer()}')"
        )



