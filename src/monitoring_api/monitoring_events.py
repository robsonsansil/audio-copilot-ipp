"""
Eventos da
Monitoring API.

I-100.10
"""

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)


@dataclass(slots=True)
class MonitoringEvents:
    """
    Armazena os
    eventos recentes
    observados pelo
    Continuous
    Monitoring.
    """

    events: list[
        object
    ] = field(
        default_factory=list,
    )

    created_at: datetime = field(
        default_factory=datetime.now,
    )

    max_size: int = 200

    @property
    def size(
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
    def is_empty(
        self,
    ) -> bool:
        """
        Não possui
        eventos.
        """

        return (
            self.size
            == 0
        )

    @property
    def is_full(
        self,
    ) -> bool:
        """
        Buffer cheio.
        """

        return (
            self.size
            >= self.max_size
        )

    @property
    def latest(
        self,
    ) -> object | None:
        """
        Último evento.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.events[
                -1
            ]
        )

    @property
    def oldest(
        self,
    ) -> object | None:
        """
        Primeiro
        evento.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.events[
                0
            ]
        )

    def add(
        self,
        event: object,
    ) -> None:
        """
        Adiciona um
        evento.
        """

        if (
            self.is_full
        ):
            self.events.pop(
                0
            )

        self.events.append(
            event
        )

    def remove(
        self,
        event: object,
    ) -> bool:
        """
        Remove um
        evento.
        """

        if (
            event
            not in self.events
        ):
            return False

        self.events.remove(
            event
        )

        return True

    def clear(
        self,
    ) -> None:
        """
        Limpa todos os
        eventos.
        """

        self.events.clear()

    def clone(
        self,
    ) -> "MonitoringEvents":
        """
        Retorna uma
        cópia dos
        eventos.
        """

        return MonitoringEvents(
            events=list(
                self.events
            ),
            created_at=(
                self.created_at
            ),
            max_size=(
                self.max_size
            ),
        )

