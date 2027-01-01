"""
Audio Copilot
-----------------
I-101 - Event Engine

Responsável por
agrupar eventos
relacionados.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)

from event_bus.event import (
    Event,
)


@dataclass(
    slots=True,
)
class EventAggregator:
    """
    Agrupa eventos
    relacionados.
    """

    def aggregate(
        self,
        events: list[
            Event
        ],
    ) -> list[
        Event
    ]:
        """
        Agrupa eventos.

        Nesta primeira
        versão nenhum
        agrupamento é
        realizado.
        """

        return list(
            events
        )

