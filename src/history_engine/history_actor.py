"""
Audio Copilot

Define os possíveis
responsáveis por uma
alteração registrada
no histórico.
"""

from __future__ import annotations

from enum import Enum


class HistoryActor(
    Enum,
):
    """
    Responsável por
    uma alteração no
    sistema.
    """

    OPERATOR = (
        "operator"
    )

    AI = (
        "ai"
    )

    SNAPSHOT = (
        "snapshot"
    )

    AUTOMATION = (
        "automation"
    )

    @property
    def is_operator(
        self,
    ) -> bool:
        """
        Indica se o
        responsável é
        um operador.
        """

        return (
            self
            is HistoryActor.OPERATOR
        )

    @property
    def is_ai(
        self,
    ) -> bool:
        """
        Indica se o
        responsável é
        a IA.
        """

        return (
            self
            is HistoryActor.AI
        )

    @property
    def is_snapshot(
        self,
    ) -> bool:
        """
        Indica se o
        responsável é
        um snapshot.
        """

        return (
            self
            is HistoryActor.SNAPSHOT
        )

    @property
    def is_automation(
        self,
    ) -> bool:
        """
        Indica se o
        responsável é
        uma automação.
        """

        return (
            self
            is HistoryActor.AUTOMATION
        )

    @property
    def label(
        self,
    ) -> str:
        """
        Retorna um
        nome amigável.
        """

        return (
            self.value
            .replace(
                "_",
                " ",
            )
            .title()
        )

    def __str__(
        self,
    ) -> str:
        """
        Representação
        textual.
        """

        return (
            self.value
        )

