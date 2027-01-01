"""
Audio Copilot

Official Driver Plugin
Behringer

Discovery scanner.
"""

from dataclasses import dataclass, field

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class BehringerScanner:
    """
    Responsável por localizar consoles Behringer na rede.
    """

    consoles: list[ConsoleInfo] = field(default_factory=list)

    def scan(self) -> list[ConsoleInfo]:
        """
        Executa uma varredura na rede.

        Nesta implementação inicial, apenas retorna os consoles
        já registrados localmente.
        """

        return list(self.consoles)

    def add_console(
        self,
        console: ConsoleInfo,
    ) -> None:
        """
        Adiciona uma console encontrada.
        """

        if console not in self.consoles:
            self.consoles.append(console)

    def remove_console(
        self,
        console: ConsoleInfo,
    ) -> None:
        """
        Remove uma console.
        """

        if console in self.consoles:
            self.consoles.remove(console)

    def clear(self) -> None:
        """
        Remove todas as consoles encontradas.
        """

        self.consoles.clear()

    @property
    def count(self) -> int:
        """
        Quantidade de consoles encontradas.
        """

        return len(self.consoles)
