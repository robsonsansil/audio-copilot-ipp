"""
Evento base do
Event Bus.

I-100.8
"""

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)
from uuid import (
    uuid4,
)

from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_metadata import (
    EventMetadata,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_type import (
    EventType,
)


@dataclass(slots=True)
class Event:
    """
    Representa um
    evento publicado
    no Event Bus.
    """

    category: EventCategory
    type: EventType

    severity: EventSeverity = (
        EventSeverity.INFO
    )

    source: str = ""
    destination: str = ""

    target: str = ""

    old_value: object | None = None
    new_value: object | None = None

    metadata: EventMetadata = field(
        default_factory=EventMetadata,
    )

    id: str = field(
        default_factory=lambda: str(
            uuid4()
        ),
    )

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    @property
    def has_source(
        self,
    ) -> bool:
        """
        Possui origem.
        """

        return (
            self.source
            != ""
        )

    @property
    def has_destination(
        self,
    ) -> bool:
        """
        Possui destino.
        """

        return (
            self.destination
            != ""
        )

    @property
    def has_target(
        self,
    ) -> bool:
        """
        Possui objeto
        afetado.
        """

        return (
            self.target
            != ""
        )

    @property
    def has_metadata(
        self,
    ) -> bool:
        """
        Possui
        metadados.
        """

        return (
            not self.metadata.is_empty
        )

    @property
    def has_changes(
        self,
    ) -> bool:
        """
        Possui valor
        anterior e
        novo valor.
        """

        return (
            self.old_value
            != self.new_value
        )

    @property
    def has_old_value(
        self,
    ) -> bool:
        """
        Possui valor
        anterior.
        """

        return (
            self.old_value
            is not None
        )

    @property
    def has_new_value(
        self,
    ) -> bool:
        """
        Possui novo
        valor.
        """

        return (
            self.new_value
            is not None
        )

    @property
    def is_info(
        self,
    ) -> bool:
        """
        Evento INFO.
        """

        return (
            self.severity
            == EventSeverity.INFO
        )

    @property
    def is_warning(
        self,
    ) -> bool:
        """
        Evento de
        alerta.
        """

        return (
            self.severity
            == EventSeverity.WARNING
        )

    @property
    def is_error(
        self,
    ) -> bool:
        """
        Evento de
        erro.
        """

        return (
            self.severity
            == EventSeverity.ERROR
        )

    @property
    def is_critical(
        self,
    ) -> bool:
        """
        Evento
        crítico.
        """

        return (
            self.severity
            == EventSeverity.CRITICAL
        )

    def clear_metadata(
        self,
    ) -> None:
        """
        Remove todos os
        metadados.
        """

        self.metadata.clear()

    def clone(
        self,
    ) -> "Event":
        """
        Retorna uma
        cópia do
        evento.
        """

        return Event(
            category=self.category,
            type=self.type,
            severity=self.severity,
            source=self.source,
            destination=self.destination,
            target=self.target,
            old_value=self.old_value,
            new_value=self.new_value,
            metadata=self.metadata.copy(),
        )

