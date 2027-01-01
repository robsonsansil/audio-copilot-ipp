"""
Filtros de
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
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_type import (
    EventType,
)


@dataclass(slots=True)
class EventFilter:
    """
    Filtro utilizado
    para selecionar
    eventos.
    """

    categories: set[
        EventCategory
    ] = field(
        default_factory=set,
    )

    types: set[
        EventType
    ] = field(
        default_factory=set,
    )

    severities: set[
        EventSeverity
    ] = field(
        default_factory=set,
    )

    sources: set[
        str
    ] = field(
        default_factory=set,
    )

    destinations: set[
        str
    ] = field(
        default_factory=set,
    )

    targets: set[
        str
    ] = field(
        default_factory=set,
    )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se não
        existe nenhum
        filtro.
        """

        return (
            not self.categories
            and not self.types
            and not self.severities
            and not self.sources
            and not self.destinations
            and not self.targets
        )

    def add_category(
        self,
        category: EventCategory,
    ) -> None:
        """
        Adiciona uma
        categoria.
        """

        self.categories.add(
            category
        )

    def add_type(
        self,
        event_type: EventType,
    ) -> None:
        """
        Adiciona um
        tipo.
        """

        self.types.add(
            event_type
        )

    def add_severity(
        self,
        severity: EventSeverity,
    ) -> None:
        """
        Adiciona uma
        severidade.
        """

        self.severities.add(
            severity
        )

    def add_source(
        self,
        source: str,
    ) -> None:
        """
        Adiciona uma
        origem.
        """

        self.sources.add(
            source
        )

    def add_destination(
        self,
        destination: str,
    ) -> None:
        """
        Adiciona um
        destino.
        """

        self.destinations.add(
            destination
        )

    def add_target(
        self,
        target: str,
    ) -> None:
        """
        Adiciona um
        alvo.
        """

        self.targets.add(
            target
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        filtros.
        """

        self.categories.clear()
        self.types.clear()
        self.severities.clear()
        self.sources.clear()
        self.destinations.clear()
        self.targets.clear()

    def matches(
        self,
        event: Event,
    ) -> bool:
        """
        Verifica se o
        evento atende
        aos filtros.
        """

        if (
            self.categories
            and event.category
            not in self.categories
        ):
            return False

        if (
            self.types
            and event.type
            not in self.types
        ):
            return False

        if (
            self.severities
            and event.severity
            not in self.severities
        ):
            return False

        if (
            self.sources
            and event.source
            not in self.sources
        ):
            return False

        if (
            self.destinations
            and event.destination
            not in self.destinations
        ):
            return False

        if (
            self.targets
            and event.target
            not in self.targets
        ):
            return False

        return True

