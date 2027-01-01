"""
Audio Copilot
-----------------
I-101 - Event Engine

Responsável por
ordenar eventos
pela prioridade.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)

from event_bus.event import (
    Event,
)
from event_bus.event_severity import (
    EventSeverity,
)


@dataclass(
    slots=True,
)
class EventPrioritizer:
    """
    Ordena eventos
    pela severidade.
    """

    def prioritize(
        self,
        events: list[
            Event
        ],
    ) -> list[
        Event
    ]:
        """
        Retorna os
        eventos
        ordenados por
        prioridade.
        """

        priority = {
            EventSeverity.CRITICAL: 3,
            EventSeverity.WARNING: 2,
            EventSeverity.INFO: 1,
        }

        return sorted(
            events,
            key=lambda event: (
                priority.get(
                    event.severity,
                    0,
                )
            ),
            reverse=True,
        )

