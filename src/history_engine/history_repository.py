"""
Audio Copilot

Repositório em memória
dos registros do
History Engine.
"""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field

from history_engine.history_filter import (
    HistoryFilter,
)
from history_engine.history_record import (
    HistoryRecord,
)


@dataclass(
    slots=True,
)
class HistoryRepository:
    """
    Armazena todos os
    registros do
    histórico.
    """

    records: list[HistoryRecord] = field(
        default_factory=list,
    )

    def add(
        self,
        record: HistoryRecord,
    ) -> None:
        """
        Adiciona um
        registro.
        """

        self.records.append(
            record,
        )

    def add_many(
        self,
        records: list[
            HistoryRecord
        ],
    ) -> None:
        """
        Adiciona vários
        registros.
        """

        self.records.extend(
            records,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        registros.
        """

        self.records.clear()

    @property
    def total_records(
        self,
    ) -> int:
        """
        Quantidade de
        registros.
        """

        return (
            len(
                self.records
            )
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se o
        repositório está
        vazio.
        """

        return (
            self.total_records
            == 0
        )

    @property
    def first(
        self,
    ) -> HistoryRecord | None:
        """
        Primeiro
        registro.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.records[0]
        )

    @property
    def last(
        self,
    ) -> HistoryRecord | None:
        """
        Último
        registro.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.records[-1]
        )

    def find(
        self,
        history_filter: HistoryFilter,
    ) -> list[HistoryRecord]:
        """
        Filtra os
        registros.
        """

        result: list[
            HistoryRecord
        ] = []

        for record in self.records:

            if not history_filter.matches_actor(
                record.actor,
            ):
                continue

            if not history_filter.matches_event(
                record.event,
            ):
                continue

            if not history_filter.matches_parameter(
                record.parameter,
            ):
                continue

            if not history_filter.matches_origin(
                record.origin,
            ):
                continue

            if not history_filter.matches_destination(
                record.destination,
            ):
                continue

            if not history_filter.matches_timestamp(
                record.timestamp,
            ):
                continue

            if (
                history_filter.changed_only
                and not record.changed
            ):
                continue

            result.append(
                record,
            )

        return result

    def __len__(
        self,
    ) -> int:
        """
        Quantidade de
        registros.
        """

        return (
            self.total_records
        )

    def __iter__(
        self,
    ):
        """
        Iterador dos
        registros.
        """

        return iter(
            self.records
        )

