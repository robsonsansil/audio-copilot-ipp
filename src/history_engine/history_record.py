"""
Audio Copilot

Representa um único
registro do histórico
de alterações.
"""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field
from datetime import datetime

from history_engine.history_actor import (
    HistoryActor,
)
from history_engine.history_event import (
    HistoryEvent,
)


@dataclass(
    slots=True,
)
class HistoryRecord:
    """
    Registro de uma
    alteração no
    sistema.
    """

    parameter: str

    old_value: object

    new_value: object

    origin: str

    destination: str

    actor: HistoryActor

    event: HistoryEvent

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    description: str = ""

    @property
    def changed(
        self,
    ) -> bool:
        """
        Indica se houve
        alteração de
        valor.
        """

        return (
            self.old_value
            != self.new_value
        )

    @property
    def is_operator(
        self,
    ) -> bool:
        """
        Alteração feita
        pelo operador.
        """

        return (
            self.actor
            is HistoryActor.OPERATOR
        )

    @property
    def is_ai(
        self,
    ) -> bool:
        """
        Alteração feita
        pela IA.
        """

        return (
            self.actor
            is HistoryActor.AI
        )

    @property
    def is_snapshot(
        self,
    ) -> bool:
        """
        Alteração feita
        pelo Snapshot.
        """

        return (
            self.actor
            is HistoryActor.SNAPSHOT
        )

    @property
    def is_automation(
        self,
    ) -> bool:
        """
        Alteração feita
        por automação.
        """

        return (
            self.actor
            is HistoryActor.AUTOMATION
        )

    @property
    def summary(
        self,
    ) -> str:
        """
        Retorna um
        resumo da
        alteração.
        """

        return (
            f"{self.parameter}: "
            f"{self.old_value} -> "
            f"{self.new_value}"
        )

    def __str__(
        self,
    ) -> str:
        """
        Representação
        textual.
        """

        return (
            self.summary
        )

