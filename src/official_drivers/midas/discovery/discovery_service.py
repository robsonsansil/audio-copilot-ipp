"""
Audio Copilot

Official Driver Plugin
Midas

Discovery service.
"""

from dataclasses import dataclass, field

from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class MidasDiscoveryService:
    """
    Responsável pela descoberta de consoles Midas na rede.

    Nesta implementação inicial o serviço mantém apenas uma
    lista de consoles descobertas em memória. Futuramente
    será integrado aos mecanismos de broadcast, multicast e
    descoberta automática do Console Driver Framework.
    """

    consoles: list[ConsoleInfo] = field(
        default_factory=list,
    )

    scanning: bool = False

    def start(self) -> None:
        """
        Inicia o processo de descoberta.
        """

        self.scanning = True

    def stop(self) -> None:
        """
        Interrompe o processo de descoberta.
        """

        self.scanning = False

    def add_console(
        self,
        console: ConsoleInfo,
    ) -> None:
        """
        Adiciona uma console descoberta.
        """

        self.consoles.append(console)

    def remove_console(
        self,
        console: ConsoleInfo,
    ) -> None:
        """
        Remove uma console descoberta.
        """

        if console in self.consoles:
            self.consoles.remove(console)

    def clear(self) -> None:
        """
        Remove todas as consoles descobertas.
        """

        self.consoles.clear()

    @property
    def discovered_count(self) -> int:
        """
        Retorna a quantidade de consoles descobertas.
        """

        return len(self.consoles)

    @property
    def is_scanning(self) -> bool:
        """
        Indica se o serviço está realizando descoberta.
        """

        return self.scanning

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"scanning={self.scanning}, "
            f"consoles={self.discovered_count})"
        )
