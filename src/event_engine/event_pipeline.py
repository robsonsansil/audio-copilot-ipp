"""
Audio Copilot IPP
-----------------
I-101 - Event Engine

Pipeline de
processamento
de eventos.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from event_bus.event import (
    Event,
)

from event_engine.event_deduplicator import (
    EventDeduplicator,
)
from event_engine.event_aggregator import (
    EventAggregator,
)
from event_engine.event_prioritizer import (
    EventPrioritizer,
)


@dataclass(
    slots=True,
)
class EventPipeline:
    """
    Executa todas
    as etapas de
    processamento
    dos eventos.
    """

    deduplicator: (
        EventDeduplicator
    ) = field(
        default_factory=(
            EventDeduplicator
        ),
    )

    aggregator: (
        EventAggregator
    ) = field(
        default_factory=(
            EventAggregator
        ),
    )

    prioritizer: (
        EventPrioritizer
    ) = field(
        default_factory=(
            EventPrioritizer
        ),
    )

    events: list[
        Event
    ] = field(
        default_factory=list,
    )

    def process(
        self,
        events: list[
            Event
        ],
    ) -> list[
        Event
    ]:
        """
        Executa o
        pipeline de
        eventos.
        """

        result = (
            self.deduplicator
            .deduplicate(
                events
            )
        )

        result = (
            self.aggregator
            .aggregate(
                result
            )
        )

        result = (
            self.prioritizer
            .prioritize(
                result
            )
        )

        self.events = (
            result
        )

        return (
            self.events
        )

    @property
    def total_events(
        self,
    ) -> int:
        """
        Quantidade de
        eventos.
        """

        return len(
            self.events
        )

    @property
    def has_events(
        self,
    ) -> bool:
        """
        Indica se
        existem
        eventos.
        """

        return (
            self.total_events
            > 0
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa o
        pipeline.
        """

        self.events.clear()