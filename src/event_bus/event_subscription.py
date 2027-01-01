"""
Assinatura de um
assinante no
Event Bus.

I-100.8
"""

from dataclasses import (
    dataclass,
    field,
)

from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_subscriber import (
    EventSubscriber,
)
from event_bus.event_type import (
    EventType,
)


@dataclass(slots=True)
class EventSubscription:
    """
    Representa uma
    assinatura de
    eventos.
    """

    subscriber: EventSubscriber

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

    enabled: bool = (
        True
    )

    @property
    def is_enabled(
        self,
    ) -> bool:
        """
        Indica se a
        assinatura está
        habilitada.
        """

        return (
            self.enabled
        )

    @property
    def has_category_filter(
        self,
    ) -> bool:
        """
        Possui filtro
        por categoria.
        """

        return (
            len(
                self.categories
            )
            > 0
        )

    @property
    def has_type_filter(
        self,
    ) -> bool:
        """
        Possui filtro
        por tipo.
        """

        return (
            len(
                self.types
            )
            > 0
        )

    @property
    def has_severity_filter(
        self,
    ) -> bool:
        """
        Possui filtro
        por severidade.
        """

        return (
            len(
                self.severities
            )
            > 0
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

    def clear_categories(
        self,
    ) -> None:
        """
        Remove todas as
        categorias.
        """

        self.categories.clear()

    def clear_types(
        self,
    ) -> None:
        """
        Remove todos os
        tipos.
        """

        self.types.clear()

    def clear_severities(
        self,
    ) -> None:
        """
        Remove todas as
        severidades.
        """

        self.severities.clear()

    def enable(
        self,
    ) -> None:
        """
        Habilita a
        assinatura.
        """

        self.enabled = (
            True
        )

    def disable(
        self,
    ) -> None:
        """
        Desabilita a
        assinatura.
        """

        self.enabled = (
            False
        )

