"""
Audio Copilot

Otimizador de
consultas do
Polling Engine.
"""

from __future__ import annotations

from collections import (
    Counter,
)
from collections.abc import (
    Iterable,
)


class PollingOptimizer:
    """
    Responsável por
    otimizar as
    consultas antes
    de enviá-las ao
    Console Adapter.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        otimizador.
        """

        self._optimized = 0
        self._duplicates_removed = 0

    @property
    def optimized(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        otimizações
        realizadas.
        """

        return (
            self._optimized
        )

    @property
    def duplicates_removed(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        comandos
        duplicados
        removidos.
        """

        return (
            self._duplicates_removed
        )

    def optimize(
        self,
        commands: Iterable[
            str,
        ],
    ) -> tuple[
        str,
        ...,
    ]:
        """
        Remove comandos
        duplicados
        preservando a
        ordem original.
        """

        optimized: list[
            str
        ] = []

        seen: set[
            str
        ] = set()

        duplicates = 0

        for command in (
            commands
        ):
            if (
                command
                in seen
            ):
                duplicates += (
                    1
                )
                continue

            seen.add(
                command,
            )

            optimized.append(
                command,
            )

        self._optimized += (
            1
        )

        self._duplicates_removed += (
            duplicates
        )

        return tuple(
            optimized,
        )

    def frequency(
        self,
        commands: Iterable[
            str,
        ],
    ) -> dict[
        str,
        int,
    ]:
        """
        Retorna a
        frequência de
        cada comando.
        """

        return dict(
            Counter(
                commands,
            ),
        )

    def should_poll(
        self,
        command: str,
        dirty_commands: set[
            str,
        ],
    ) -> bool:
        """
        Determina se um
        comando deve ser
        consultado.

        Nesta primeira
        versão, apenas
        comandos
        marcados como
        alterados serão
        executados.
        """

        return (
            command
            in dirty_commands
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia as
        estatísticas do
        otimizador.
        """

        self._optimized = (
            0
        )

        self._duplicates_removed = (
            0
        )

