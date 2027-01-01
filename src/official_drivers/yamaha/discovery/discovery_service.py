"""
Audio Copilot

Official Driver Plugin
Yamaha

Discovery service.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.discovery.discovery_result import (
    DiscoveryResult,
)
from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


@dataclass(slots=True)
class YamahaDiscoveryService:
    """
    Serviço de descoberta de consoles Yamaha.

    Nesta implementação inicial, o serviço fornece apenas a
    infraestrutura necessária para futuras implementações de
    descoberta automática.

    Futuramente este componente será responsável por:

    - descoberta via Broadcast UDP;
    - descoberta via Multicast;
    - descoberta via mDNS;
    - descoberta via SSDP;
    - descoberta manual por IP;
    - identificação automática da console;
    - integração com o Device Discovery Engine.
    """

    plugin: YamahaPlugin = field(default_factory=YamahaPlugin)

    _running: bool = False

    def start(self) -> None:
        """
        Inicia o serviço de descoberta.
        """

        self._running = True

    def stop(self) -> None:
        """
        Interrompe o serviço de descoberta.
        """

        self._running = False

    def is_running(self) -> bool:
        """
        Indica se o serviço está em execução.
        """

        return self._running

    def discover(self) -> list[DiscoveryResult]:
        """
        Executa uma busca por consoles Yamaha.

        Nesta implementação inicial nenhuma console é
        descoberta.
        """

        return []

    def manufacturer(self) -> str:
        """
        Retorna o fabricante associado ao serviço.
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



