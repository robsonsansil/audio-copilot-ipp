"""
Audio Copilot

Official Driver Plugin
Behringer

Discovery device filter.
"""

from dataclasses import dataclass

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class BehringerDeviceFilter:
    """
    Responsável por filtrar consoles Behringer encontradas
    durante o processo de descoberta na rede.
    """

    manufacturer: str = "Behringer"

    family: str | None = None

    online_only: bool = False

    def match(
        self,
        console: ConsoleInfo,
    ) -> bool:
        """
        Verifica se uma console atende aos critérios do filtro.
        """

        if console.manufacturer != self.manufacturer:
            return False

        if (
            self.family is not None
            and console.family != self.family
        ):
            return False

        if self.online_only and not console.online:
            return False

        return True

    def filter(
        self,
        consoles: list[ConsoleInfo],
    ) -> list[ConsoleInfo]:
        """
        Retorna apenas as consoles que atendem aos critérios.
        """

        return [
            console
            for console in consoles
            if self.match(console)
        ]
