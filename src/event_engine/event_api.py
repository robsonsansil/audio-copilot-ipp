
"""
Audio Copilot
-----------------
I-101 - Event Engine

API pública do
Event Engine.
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

from event_engine.event_engine import (
    EventEngine,
)


@dataclass(
    slots=True,
)
class EventAPI:
    """
    Fachada pública
    do Event
    Engine.
    """

    engine: (
        EventEngine
    ) = field(
        default_factory=(
            EventEngine
        ),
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

        return (
            self.engine.process(
                changes
            )
        )

    @property
    def events(
        self,
    ) -> list[
        Event
    ]:
        """
        Retorna os
        eventos
        gerados.
        """

        return (
            self.engine.events
        )

    @property
    def metrics(
        self,
    ):
        """
        Retorna as
        métricas.
        """

        return (
            self.engine.metrics
        )

    @property
    def diagnostics(
        self,
    ):
        """
        Retorna os
        diagnósticos.
        """

        return (
            self.engine.diagnostics
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa o
        estado da
        API.
        """

        self.engine.clear()

    def reset(
        self,
    ) -> None:
        """
        Reinicia o
        Event
        Engine.
        """

        self.engine.reset()

