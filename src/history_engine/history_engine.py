"""
Audio Copilot

History Engine.

Responsável por
registrar e consultar
todo o histórico de
alterações do sistema.
"""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field

from history_engine.history_actor import (
    HistoryActor,
)
from history_engine.history_event import (
    HistoryEvent,
)
from history_engine.history_filter import (
    HistoryFilter,
)
from history_engine.history_record import (
    HistoryRecord,
)
from history_engine.history_repository import (
    HistoryRepository,
)
from history_engine.history_snapshot import (
    HistorySnapshot,
)


@dataclass(
    slots=True,
)
class HistoryEngine:
    """
    Engine principal do
    histórico.
    """

    repository: HistoryRepository = field(
        default_factory=HistoryRepository,
    )

    snapshot: HistorySnapshot = field(
        default_factory=HistorySnapshot,
    )

    def record(
        self,
        *,
        parameter: str,
        old_value: object,
        new_value: object,
        origin: str,
        destination: str,
        actor: HistoryActor,
        event: HistoryEvent,
        description: str = "",
    ) -> HistoryRecord:
        """
        Cria um novo
        registro de
        histórico.
        """

        record = (
            HistoryRecord(
                parameter=parameter,
                old_value=old_value,
                new_value=new_value,
                origin=origin,
                destination=destination,
                actor=actor,
                event=event,
                description=description,
            )
        )

        self.repository.add(
            record,
        )

        self.snapshot.add(
            record,
        )

        self.snapshot.update_sequence()

        self.snapshot.update_timestamp()

        return (
            record
        )

    def find(
        self,
        history_filter: HistoryFilter,
    ) -> list[
        HistoryRecord
    ]:
        """
        Pesquisa os
        registros.
        """

        return (
            self.repository.find(
                history_filter,
            )
        )

    @property
    def total_records(
        self,
    ) -> int:
        """
        Total de
        registros.
        """

        return (
            self.repository.total_records
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se não há
        registros.
        """

        return (
            self.repository.is_empty
        )

    @property
    def first_record(
        self,
    ) -> HistoryRecord | None:
        """
        Primeiro
        registro.
        """

        return (
            self.repository.first
        )

    @property
    def last_record(
        self,
    ) -> HistoryRecord | None:
        """
        Último
        registro.
        """

        return (
            self.repository.last
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa todo o
        histórico.
        """

        self.repository.clear()

        self.snapshot.clear()

    def create_snapshot(
        self,
    ) -> HistorySnapshot:
        """
        Retorna um novo
        snapshot do
        histórico.
        """

        snapshot = (
            HistorySnapshot()
        )

        snapshot.records.extend(
            self.repository.records,
        )

        snapshot.sequence = (
            self.snapshot.sequence
        )

        snapshot.update_timestamp()

        return (
            snapshot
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
            self.repository,
        )

