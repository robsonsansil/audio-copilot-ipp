"""
Estatísticas do
Continuous
Monitoring.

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
class MonitoringStatistics:
    """
    Estatísticas da
    Monitoring API.
    """

    total_queries: int = 0

    successful_queries: int = 0

    failed_queries: int = 0

    total_events: int = 0

    total_history_records: int = 0

    total_snapshots: int = 0

    total_metrics_updates: int = 0

    total_status_requests: int = 0

    created_at: datetime = field(
        default_factory=datetime.now,
    )

    @property
    def success_rate(
        self,
    ) -> float:
        """
        Taxa de
        sucesso em
        percentual.
        """

        if (
            self.total_queries
            == 0
        ):
            return 0.0

        return (
            self.successful_queries
            * 100.0
            / self.total_queries
        )

    @property
    def failure_rate(
        self,
    ) -> float:
        """
        Taxa de
        falhas em
        percentual.
        """

        if (
            self.total_queries
            == 0
        ):
            return 0.0

        return (
            self.failed_queries
            * 100.0
            / self.total_queries
        )

    @property
    def has_queries(
        self,
    ) -> bool:
        """
        Existem
        consultas
        registradas.
        """

        return (
            self.total_queries
            > 0
        )

    def register_success(
        self,
    ) -> None:
        """
        Registra uma
        consulta com
        sucesso.
        """

        self.total_queries += (
            1
        )

        self.successful_queries += (
            1
        )

    def register_failure(
        self,
    ) -> None:
        """
        Registra uma
        consulta com
        falha.
        """

        self.total_queries += (
            1
        )

        self.failed_queries += (
            1
        )

    def register_event(
        self,
    ) -> None:
        """
        Registra um
        evento.
        """

        self.total_events += (
            1
        )

    def register_history(
        self,
    ) -> None:
        """
        Registra um
        item no
        histórico.
        """

        self.total_history_records += (
            1
        )

    def register_snapshot(
        self,
    ) -> None:
        """
        Registra um
        snapshot.
        """

        self.total_snapshots += (
            1
        )

    def register_metrics_update(
        self,
    ) -> None:
        """
        Registra uma
        atualização
        das métricas.
        """

        self.total_metrics_updates += (
            1
        )

    def register_status_request(
        self,
    ) -> None:
        """
        Registra uma
        atualização
        do status.
        """

        self.total_status_requests += (
            1
        )

    def clear(
        self,
    ) -> None:
        """
        Reinicia as
        estatísticas.
        """

        self.total_queries = 0

        self.successful_queries = 0

        self.failed_queries = 0

        self.total_events = 0

        self.total_history_records = 0

        self.total_snapshots = 0

        self.total_metrics_updates = 0

        self.total_status_requests = 0

        self.created_at = (
            datetime.now()
        )

    def clone(
        self,
    ) -> "MonitoringStatistics":
        """
        Retorna uma
        cópia das
        estatísticas.
        """

        return MonitoringStatistics(
            total_queries=(
                self.total_queries
            ),
            successful_queries=(
                self.successful_queries
            ),
            failed_queries=(
                self.failed_queries
            ),
            total_events=(
                self.total_events
            ),
            total_history_records=(
                self.total_history_records
            ),
            total_snapshots=(
                self.total_snapshots
            ),
            total_metrics_updates=(
                self.total_metrics_updates
            ),
            total_status_requests=(
                self.total_status_requests
            ),
            created_at=(
                self.created_at
            ),
        )

