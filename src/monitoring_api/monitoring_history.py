"""
Histórico da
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
class MonitoringHistory:
    """
    Armazena o
    histórico recente
    do Continuous
    Monitoring.
    """

    records: list[
        object
    ] = field(
        default_factory=list,
    )

    created_at: datetime = field(
        default_factory=datetime.now,
    )

    max_size: int = 100

    @property
    def size(
        self,
    ) -> int:
        """
        Quantidade de
        registros.
        """

        return len(
            self.records
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Histórico
        vazio.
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
        Histórico
        cheio.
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
        Último
        registro.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.records[
                -1
            ]
        )

    @property
    def oldest(
        self,
    ) -> object | None:
        """
        Primeiro
        registro.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.records[
                0
            ]
        )

    def add(
        self,
        record: object,
    ) -> None:
        """
        Adiciona um
        registro ao
        histórico.
        """

        if (
            self.is_full
        ):
            self.records.pop(
                0
            )

        self.records.append(
            record
        )

    def remove(
        self,
        record: object,
    ) -> bool:
        """
        Remove um
        registro.
        """

        if (
            record
            not in self.records
        ):
            return False

        self.records.remove(
            record
        )

        return True

    def clear(
        self,
    ) -> None:
        """
        Limpa o
        histórico.
        """

        self.records.clear()

    def clone(
        self,
    ) -> "MonitoringHistory":
        """
        Retorna uma
        cópia do
        histórico.
        """

        return MonitoringHistory(
            records=list(
                self.records
            ),
            created_at=(
                self.created_at
            ),
            max_size=(
                self.max_size
            ),
        )

