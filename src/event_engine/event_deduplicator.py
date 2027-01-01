"""
Audio Copilot
-----------------
I-101 - Event Engine

Responsável por
remover eventos
duplicados.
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
class EventDeduplicator:
    """
    Remove eventos
    duplicados.
    """

    def deduplicate(
        self,
        events: list[
            Event
        ],
    ) -> list[
        Event
    ]:
        """
        Remove
        duplicidades.
        """

        unique: list[
            Event
        ] = []

        signatures: set[
            tuple[
                object,
                ...
            ]
        ] = set()

        for event in (
            events
        ):

            signature = (
                event.category,
                event.type,
                event.severity,
                event.source,
                event.destination,
                event.target,
                event.old_value,
                event.new_value,
            )

            if (
                signature
                in signatures
            ):
                continue

            signatures.add(
                signature
            )

            unique.append(
                event
            )

        return (
            unique
        )

