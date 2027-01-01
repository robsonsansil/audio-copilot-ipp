"""
Audio Copilot

Filtros utilizados
para pesquisa do
histórico.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from history_engine.history_actor import (
    HistoryActor,
)
from history_engine.history_event import (
    HistoryEvent,
)


@dataclass(
    slots=True,
)
class HistoryFilter:
    """
    Define critérios
    para filtrar
    registros do
    histórico.
    """

    actor: HistoryActor | None = None

    event: HistoryEvent | None = None

    parameter: str | None = None

    origin: str | None = None

    destination: str | None = None

    start_time: datetime | None = None

    end_time: datetime | None = None

    changed_only: bool = False

    @property
    def has_filters(
        self,
    ) -> bool:
        """
        Indica se existe
        algum filtro
        ativo.
        """

        return any(
            (
                self.actor is not None,
                self.event is not None,
                self.parameter is not None,
                self.origin is not None,
                self.destination is not None,
                self.start_time is not None,
                self.end_time is not None,
                self.changed_only,
            )
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os filtros.
        """

        self.actor = None

        self.event = None

        self.parameter = None

        self.origin = None

        self.destination = None

        self.start_time = None

        self.end_time = None

        self.changed_only = False

    def matches_actor(
        self,
        actor: HistoryActor,
    ) -> bool:
        """
        Verifica o
        responsável.
        """

        if (
            self.actor
            is None
        ):
            return True

        return (
            actor
            is self.actor
        )

    def matches_event(
        self,
        event: HistoryEvent,
    ) -> bool:
        """
        Verifica o
        evento.
        """

        if (
            self.event
            is None
        ):
            return True

        return (
            event
            is self.event
        )

    def matches_parameter(
        self,
        parameter: str,
    ) -> bool:
        """
        Verifica o
        parâmetro.
        """

        if (
            self.parameter
            is None
        ):
            return True

        return (
            parameter
            == self.parameter
        )

    def matches_origin(
        self,
        origin: str,
    ) -> bool:
        """
        Verifica a
        origem.
        """

        if (
            self.origin
            is None
        ):
            return True

        return (
            origin
            == self.origin
        )

    def matches_destination(
        self,
        destination: str,
    ) -> bool:
        """
        Verifica o
        destino.
        """

        if (
            self.destination
            is None
        ):
            return True

        return (
            destination
            == self.destination
        )

    def matches_timestamp(
        self,
        timestamp: datetime,
    ) -> bool:
        """
        Verifica o
        período.
        """

        if (
            self.start_time
            is not None
            and timestamp
            < self.start_time
        ):
            return False

        if (
            self.end_time
            is not None
            and timestamp
            > self.end_time
        ):
            return False

        return True

