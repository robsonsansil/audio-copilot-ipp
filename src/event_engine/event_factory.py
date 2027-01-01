"""
Audio Copilot
-----------------
I-101 - Event Engine

Factory responsável
por converter uma
alteração em um
evento.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from state_synchronizer.change_record import (
    ChangeRecord,
)

from event_bus.event import (
    Event,
)

from event_engine.change_rule import (
    ChangeRule,
)
from event_engine.event_builder import (
    EventBuilder,
)
from event_engine.event_context import (
    EventContext,
)


@dataclass(
    slots=True,
)
class EventFactory:
    """
    Factory oficial
    de criação de
    eventos.
    """

    builder: EventBuilder = field(
        default_factory=(
            EventBuilder
        ),
    )

    def create(
        self,
        rule: ChangeRule,
        change: ChangeRecord,
    ) -> Event:
        """
        Constrói um
        evento a partir
        de uma regra
        e uma alteração.
        """

        context = EventContext(
            change=(
                change
            ),
            rule=(
                rule
            ),
        )

        context.source = (
            change.object_name
        )

        context.target = (
            change.property_name
        )

        return self.builder.build(
            context
        )

