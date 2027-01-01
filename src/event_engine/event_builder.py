
"""
Audio Copilot
-----------------
I-101 - Event Engine

Constrói objetos
Event a partir de
um EventContext.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)

from event_bus.event import (
    Event,
)

from event_engine.event_context import (
    EventContext,
)


@dataclass(
    slots=True,
)
class EventBuilder:
    """
    Responsável por
    construir um
    Event utilizando
    um EventContext.
    """

    def build(
        self,
        context: EventContext,
    ) -> Event:
        """
        Constrói um
        evento.
        """

        return Event(
            category=(
                context.rule
                .event_category
            ),
            type=(
                context.rule
                .event_type
            ),
            severity=(
                context.rule
                .event_severity
            ),
            source=(
                context.source
            ),
            destination=(
                context.destination
            ),
            target=(
                context.target
            ),
            old_value=(
                context.change
                .old_value
            ),
            new_value=(
                context.change
                .new_value
            ),
        )

