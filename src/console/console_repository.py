"""
Audio Copilot 

Repositório de consoles
suportados pelo sistema.
"""

from console.console import (
    Console,
)


class ConsoleRepository:
    """
    Responsável por armazenar
    os consoles conhecidos
    pelo Audio Copilot.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        repositório.
        """

        self._consoles: list[
            Console
        ] = []

    def add(
        self,
        console: Console,
    ) -> None:
        """
        Adiciona um console
        ao repositório.
        """

        self._consoles.append(
            console,
        )

    def get_all(
        self,
    ) -> list[
        Console
    ]:
        """
        Retorna todos os
        consoles cadastrados.
        """

        return list(
            self._consoles,
        )

    def get_by_name(
        self,
        name: str,
    ) -> Console | None:
        """
        Localiza um console
        pelo nome do modelo.
        """

        for console in self._consoles:

            if (
                console.name.lower()
                == name.lower()
            ):
                return console

        return None

    def get_connected(
        self,
    ) -> list[
        Console
    ]:
        """
        Retorna todos os
        consoles conectados.
        """

        return [
            console
            for console
            in self._consoles
            if console.connected
        ]

    def remove(
        self,
        console: Console,
    ) -> None:
        """
        Remove um console
        do repositório.
        """

        self._consoles.remove(
            console,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        consoles.
        """

        self._consoles.clear()

    def count(
        self,
    ) -> int:
        """
        Retorna a quantidade
        de consoles.
        """

        return len(
            self._consoles,
        )

