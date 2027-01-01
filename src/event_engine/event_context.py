
"""
Audio Copilot
-----------------
I-101 - Event Engine

Contexto utilizado
durante a criação
de um evento.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)

from state_synchronizer.change_record import (
    ChangeRecord,
)

from event_engine.change_rule import (
    ChangeRule,
)


@dataclass(
    slots=True,
)
class EventContext:
    """
    Reúne todas as
    informações
    necessárias para
    construir um
    evento.
    """

    change: (
        ChangeRecord
    )

    rule: (
        ChangeRule
    )

    source: str = ""

    destination: str = ""

    target: str = ""

    @property
    def has_destination(
        self,
    ) -> bool:
        """
        Indica se existe
        destino.
        """

        return (
            self.destination
            != ""
        )

    @property
    def has_target(
        self,
    ) -> bool:
        """
        Indica se existe
        alvo.
        """

        return (
            self.target
            != ""
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa os
        campos
        auxiliares.
        """

        self.source = ""

        self.destination = ""

        self.target = ""

