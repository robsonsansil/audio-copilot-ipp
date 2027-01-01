"""
Audio Copilot

Gerenciador de lotes
do Polling Engine.
"""

from __future__ import annotations

from collections.abc import (
    Iterable,
)


class PollingBatch:
    """
    Agrupa comandos
    para reduzir a
    quantidade de
    consultas ao
    Console Adapter.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa um
        lote vazio.
        """

        self._commands: list[
            str
        ] = []

    @property
    def commands(
        self,
    ) -> list[str]:
        """
        Retorna uma
        cópia dos
        comandos do
        lote.
        """

        return list(
            self._commands,
        )

    @property
    def size(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        comandos do
        lote.
        """

        return len(
            self._commands,
        )

    def add(
        self,
        command: str,
    ) -> None:
        """
        Adiciona um
        comando ao
        lote.
        """

        if (
            command
            not in self._commands
        ):
            self._commands.append(
                command,
            )

    def extend(
        self,
        commands: Iterable[
            str,
        ],
    ) -> None:
        """
        Adiciona vários
        comandos ao
        lote.
        """

        for command in (
            commands
        ):
            self.add(
                command,
            )

    def remove(
        self,
        command: str,
    ) -> bool:
        """
        Remove um
        comando do
        lote.

        Retorna True
        caso exista.
        """

        if (
            command
            in self._commands
        ):
            self._commands.remove(
                command,
            )

            return True

        return False

    def contains(
        self,
        command: str,
    ) -> bool:
        """
        Verifica se um
        comando já está
        presente.
        """

        return (
            command
            in self._commands
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os comandos do
        lote.
        """

        self._commands.clear()

    def is_empty(
        self,
    ) -> bool:
        """
        Indica se o
        lote está
        vazio.
        """

        return (
            self.size
            == 0
        )

    def build(
        self,
    ) -> tuple[
        str,
        ...,
    ]:
        """
        Retorna um lote
        imutável pronto
        para execução.
        """

        return tuple(
            self._commands,
        )

