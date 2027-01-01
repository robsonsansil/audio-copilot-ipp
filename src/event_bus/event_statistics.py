"""
Estatísticas do
Event Bus.

I-100.8
"""

from dataclasses import (
    dataclass,
)

from event_bus.event_history import (
    EventHistory,
)
from event_bus.event_severity import (
    EventSeverity,
)


@dataclass(slots=True)
class EventStatistics:
    """
    Calcula
    estatísticas do
    histórico de
    eventos.
    """

    history: EventHistory

    @property
    def total_events(
        self,
    ) -> int:
        """
        Total de
        eventos.
        """

        return (
            self.history.total_events
        )

    @property
    def total_info(
        self,
    ) -> int:
        """
        Total de
        eventos INFO.
        """

        return sum(
            1
            for event
            in self.history
            if (
                event.severity
                == EventSeverity.INFO
            )
        )

    @property
    def total_warning(
        self,
    ) -> int:
        """
        Total de
        eventos
        WARNING.
        """

        return sum(
            1
            for event
            in self.history
            if (
                event.severity
                == EventSeverity.WARNING
            )
        )

    @property
    def total_error(
        self,
    ) -> int:
        """
        Total de
        eventos
        ERROR.
        """

        return sum(
            1
            for event
            in self.history
            if (
                event.severity
                == EventSeverity.ERROR
            )
        )

    @property
    def total_critical(
        self,
    ) -> int:
        """
        Total de
        eventos
        CRITICAL.
        """

        return sum(
            1
            for event
            in self.history
            if (
                event.severity
                == EventSeverity.CRITICAL
            )
        )

    @property
    def has_events(
        self,
    ) -> bool:
        """
        Indica se há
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
        histórico.
        """

        self.history.clear()

