
"""
Audio Copilot
-----------------
I-101 - Event Engine

Traduz uma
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

from event_engine.change_mapper import (
    ChangeMapper,
)
from event_engine.event_factory import (
    EventFactory,
)
from event_engine.change_rule import (
    ChangeRule,
)


@dataclass(
    slots=True,
)
class EventTranslator:
    """
    Traduz uma
    alteração em
    um evento.
    """

    mapper: (
        ChangeMapper
    ) = field(
        default_factory=(
            ChangeMapper
        ),
    )

    factory: (
        EventFactory
    ) = field(
        default_factory=(
            EventFactory
        ),
    )

    def translate(
        self,
        change: ChangeRecord,
    ) -> Event | None:
        """
        Traduz uma
        alteração em
        um evento.
        """

        rule: (
            ChangeRule
            | None
        ) = (
            self.mapper.map(
                change
            )
        )

        if (
            rule
            is None
        ):
            return None

        return (
            self.factory.create(
                rule,
                change,
            )
        )

