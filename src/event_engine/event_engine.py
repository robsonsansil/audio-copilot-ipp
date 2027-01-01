
"""
Audio Copilot
-----------------
I-101 - Event Engine

Motor principal
responsável por
converter
alterações em
eventos.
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
from event_engine.change_rule import (
    ChangeRule,
)
from event_engine.event_factory import (
    EventFactory,
)
from event_engine.event_pipeline import (
    EventPipeline,
)
from event_engine.event_metrics import (
    EventMetrics,
)
from event_engine.event_diagnostics import (
    EventDiagnostics,
)


@dataclass(
    slots=True,
)
class EventEngine:
    """
    Motor principal
    do Event
    Engine.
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

    pipeline: (
        EventPipeline
    ) = field(
        default_factory=(
            EventPipeline
        ),
    )

    metrics: (
        EventMetrics
    ) = field(
        default_factory=(
            EventMetrics
        ),
    )

    diagnostics: (
        EventDiagnostics
    ) = field(
        default_factory=(
            EventDiagnostics
        ),
    )

    events: list[
        Event
    ] = field(
        default_factory=list,
    )

    def process(
        self,
        changes: list[
            ChangeRecord
        ],
    ) -> list[
        Event
    ]:
        """
        Processa uma
        lista de
        alterações.
        """

        generated: list[
            Event
        ] = []

        for change in (
            changes
        ):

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
                continue

            event = (
                self.factory.create(
                    rule,
                    change,
                )
            )

            generated.append(
                event
            )

            self.metrics.register_event()

            self.metrics.register_translation()

        self.events = (
            self.pipeline.process(
                generated
            )
        )

        self.metrics.register_pipeline()

        self.diagnostics.metrics = (
            self.metrics
        )

        self.diagnostics.analyze()

        return (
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

    @property
    def total_events(
        self,
    ) -> int:
        """
        Total de
        eventos.
        """

        return len(
            self.events
        )

    def count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        eventos.
        """

        return (
            self.total_events
        )

    def last_event(
        self,
    ) -> Event | None:
        """
        Retorna o
        último
        evento.
        """

        if (
            not self.events
        ):
            return None

        return (
            self.events[-1]
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa todo o
        estado do
        engine.
        """

        self.events.clear()

        self.pipeline.clear()

        self.metrics.clear()

        self.diagnostics.clear()

    def reset(
        self,
    ) -> None:
        """
        Reinicia o
        Event
        Engine.
        """

        self.clear()

