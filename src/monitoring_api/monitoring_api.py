"""
API oficial do
Continuous
Monitoring.

I-100.10
"""

from dataclasses import (
    dataclass,
    field,
)

from monitoring_api.monitoring_events import (
    MonitoringEvents,
)
from monitoring_api.monitoring_history import (
    MonitoringHistory,
)
from monitoring_api.monitoring_metrics import (
    MonitoringMetrics,
)
from monitoring_api.monitoring_query import (
    MonitoringQuery,
)
from monitoring_api.monitoring_response import (
    MonitoringResponse,
)
from monitoring_api.monitoring_snapshot import (
    MonitoringSnapshot,
)
from monitoring_api.monitoring_statistics import (
    MonitoringStatistics,
)
from monitoring_api.monitoring_status import (
    MonitoringStatus,
)


@dataclass(slots=True)
class MonitoringAPI:
    """
    Interface única
    de acesso ao
    estado do
    Continuous
    Monitoring.
    """

    status: MonitoringStatus = field(
        default_factory=MonitoringStatus,
    )

    snapshot: MonitoringSnapshot = field(
        default_factory=MonitoringSnapshot,
    )

    history: MonitoringHistory = field(
        default_factory=MonitoringHistory,
    )

    metrics: MonitoringMetrics = field(
        default_factory=MonitoringMetrics,
    )

    events: MonitoringEvents = field(
        default_factory=MonitoringEvents,
    )

    statistics: MonitoringStatistics = field(
        default_factory=MonitoringStatistics,
    )

    def execute(
        self,
        query: MonitoringQuery,
    ) -> MonitoringResponse:
        """
        Executa uma
        consulta.
        """

        response = (
            MonitoringResponse()
        )

        response.status = (
            self.status.clone()
        )

        response.snapshot = (
            self.snapshot.clone()
        )

        response.history = (
            self.history.records.copy()
        )

        response.metrics = (
            self.metrics.clone()
        )

        response.events = (
            self.events.events.copy()
        )

        response.statistics = (
            self.statistics.clone()
        )

        response.console_model = (
            self.snapshot.console_state
        )

        response.signal_graph = (
            self.snapshot.signal_graph
        )

        response.message = (
            "Consulta realizada."
        )

        self.statistics.register_success()

        return response

    def add_event(
        self,
        event: object,
    ) -> None:
        """
        Adiciona um
        evento.
        """

        self.events.add(
            event
        )

        self.statistics.register_event()

    def add_history(
        self,
        record: object,
    ) -> None:
        """
        Adiciona um
        registro ao
        histórico.
        """

        self.history.add(
            record
        )

        self.statistics.register_history()

    def update_snapshot(
        self,
        snapshot: MonitoringSnapshot,
    ) -> None:
        """
        Atualiza o
        snapshot.
        """

        self.snapshot = (
            snapshot.clone()
        )

        self.statistics.register_snapshot()

    def update_metrics(
        self,
        metrics: MonitoringMetrics,
    ) -> None:
        """
        Atualiza as
        métricas.
        """

        self.metrics = (
            metrics.clone()
        )

        self.statistics.register_metrics_update()

    def update_status(
        self,
        status: MonitoringStatus,
    ) -> None:
        """
        Atualiza o
        estado.
        """

        self.status = (
            status.clone()
        )

        self.statistics.register_status_request()

    def clear(
        self,
    ) -> None:
        """
        Limpa toda a
        API.
        """

        self.status.clear()

        self.snapshot.clear()

        self.history.clear()

        self.metrics.clear()

        self.events.clear()

        self.statistics.clear()

    @property
    def total_events(
        self,
    ) -> int:
        """
        Total de
        eventos.
        """

        return (
            self.events.size
        )

    @property
    def total_history(
        self,
    ) -> int:
        """
        Total do
        histórico.
        """

        return (
            self.history.size
        )

