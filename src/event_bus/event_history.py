"""
Histórico de
eventos do
Event Bus.

I-100.8
"""

from dataclasses import (
    dataclass,
    field,
)

from event_bus.event import (
    Event,
)
from event_bus.event_filter import (
    EventFilter,
)


@dataclass(slots=True)
class EventHistory:
    """
    Armazena o
    histórico de
    eventos
    publicados.
    """

    events: list[
        Event
    ] = field(
        default_factory=list,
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

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se o
        histórico está
        vazio.
        """

        return (
            self.total_events
            == 0
        )

    @property
    def first_event(
        self,
    ) -> Event | None:
        """
        Primeiro
        evento.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.events[0]
        )

    @property
    def last_event(
        self,
    ) -> Event | None:
        """
        Último
        evento.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.events[-1]
        )

    def add(
        self,
        event: Event,
    ) -> None:
        """
        Adiciona um
        evento.
        """

        self.events.append(
            event
        )

    def extend(
        self,
        events: list[
            Event
        ],
    ) -> None:
        """
        Adiciona
        vários
        eventos.
        """

        self.events.extend(
            events
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os eventos.
        """

        self.events.clear()

    def find(
        self,
        event_filter: EventFilter,
    ) -> list[
        Event
    ]:
        """
        Busca eventos
        utilizando um
        filtro.
        """

        return [
            event
            for event
            in self.events
            if event_filter.matches(
                event
            )
        ]

    def to_list(
        self,
    ) -> list[
        Event
    ]:
        """
        Retorna uma
        cópia da
        lista.
        """

        return list(
            self.events
        )

    def __len__(
        self,
    ) -> int:
        """
        Quantidade de
        eventos.
        """

        return (
            self.total_events
        )

    def __iter__(
        self,
    ):
        """
        Iterador do
        histórico.
        """

        return iter(
            self.events
        )

