"""
Audio Copilot

Snapshot contendo
todos os registros
de histórico de um
determinado momento.
"""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field
from datetime import datetime

from history_engine.history_record import (
    HistoryRecord,
)


@dataclass(
    slots=True,
)
class HistorySnapshot:
    """
    Snapshot do
    histórico.
    """

    records: list[HistoryRecord] = field(
        default_factory=list,
    )

    sequence: int = 0

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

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
        snapshot está
        vazio.
        """

        return (
            self.total_records
            == 0
        )

    @property
    def first_record(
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
    def last_record(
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

    def clear(
        self,
    ) -> None:
        """
        Limpa o
        snapshot.
        """

        self.records.clear()

        self.sequence = 0

        self.timestamp = (
            datetime.now()
        )

    def update_sequence(
        self,
    ) -> int:
        """
        Incrementa a
        sequência.
        """

        self.sequence += 1

        return (
            self.sequence
        )

    def update_timestamp(
        self,
    ) -> None:
        """
        Atualiza o
        timestamp.
        """

        self.timestamp = (
            datetime.now()
        )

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

