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

    Nesta implementação inicial o gerenciador apenas mantém
    seu estado de inicialização.

    Futuramente este componente será responsável por:

    - publicação de eventos;
    - assinatura de eventos;
    - cancelamento de inscrições;
    - distribuição de eventos;
    - processamento assíncrono;
    - integração com o Event Engine do Audio Copilot.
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
        Indica se o gerenciador está em execução.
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
        Retorna a versão do plugin.
        """

        return self.plugin.version

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"running={self._running}, "
            f"manufacturer='{self.manufacturer()}')"
        )



