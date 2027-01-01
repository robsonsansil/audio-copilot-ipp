"""
Métricas do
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
class MonitoringMetrics:
    """
    Armazena as
    métricas do
    monitoramento.
    """

    total_events: int = 0

    events_per_second: float = (
        0.0
    )

    average_latency_ms: float = (
        0.0
    )

    created_at: datetime = field(
        default_factory=datetime.now,
    )

    _latency_sum: float = field(
        default=0.0,
        init=False,
        repr=False,
    )

    _latency_count: int = field(
        default=0,
        init=False,
        repr=False,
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

    def register_latency(
        self,
        latency_ms: float,
    ) -> None:
        """
        Registra uma
        latência.
        """

        self._latency_sum += (
            latency_ms
        )

        self._latency_count += (
            1
        )

        self.average_latency_ms = (
            self._latency_sum
            / self._latency_count
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa todas as
        métricas.
        """

        self.total_events = 0

        self.events_per_second = (
            0.0
        )

        self.average_latency_ms = (
            0.0
        )

        self._latency_sum = (
            0.0
        )

        self._latency_count = 0

        self.created_at = (
            datetime.now()
        )

    def clone(
        self,
    ) -> "MonitoringMetrics":
        """
        Retorna uma
        cópia das
        métricas.
        """

        clone = (
            MonitoringMetrics(
                total_events=(
                    self.total_events
                ),
                events_per_second=(
                    self.events_per_second
                ),
                average_latency_ms=(
                    self.average_latency_ms
                ),
                created_at=(
                    self.created_at
                ),
            )
        )

        clone._latency_sum = (
            self._latency_sum
        )

        clone._latency_count = (
            self._latency_count
        )

        return clone

