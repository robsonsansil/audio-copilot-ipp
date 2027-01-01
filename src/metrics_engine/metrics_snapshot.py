"""
Audio Copilot

Snapshot completo
das métricas do
sistema.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)

from metrics_engine.audio_metrics import (
    AudioMetrics,
)
from metrics_engine.system_metrics import (
    SystemMetrics,
)

from metrics_engine.metric_record import (
    MetricRecord,
)

from metrics_engine.metric_level import (
    MetricLevel,
)


@dataclass(
    slots=True,
)
class MetricsSnapshot:
    """
    Snapshot contendo
    todas as métricas
    monitoradas pelo
    sistema.
    """

    audio: AudioMetrics = field(
        default_factory=AudioMetrics,
    )

    system: SystemMetrics = field(
        default_factory=SystemMetrics,
    )

    sequence: int = (
        0
    )

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    @property
    def total_metrics(
        self,
    ) -> int:
        """
        Retorna o total
        de métricas.
        """

        return len(
            self.all_metrics,
        )

    @property
    def all_metrics(
        self,
    ) -> list[MetricRecord]:
        """
        Retorna todas
        as métricas.
        """

        return (
            self.audio.all_metrics
            + self.system.all_metrics
        )

    @property
    def has_warning(
        self,
    ) -> bool:
        """
        Indica se existe
        alguma métrica
        em alerta.
        """

        return any(
            metric.level
            == MetricLevel.WARNING
            for metric in
            self.all_metrics
        )

    @property
    def has_critical(
        self,
    ) -> bool:
        """
        Indica se existe
        alguma métrica
        crítica.
        """

        return any(
            metric.level
            == MetricLevel.CRITICAL
            for metric in
            self.all_metrics
        )

    def next_sequence(
        self,
    ) -> None:
        """
        Incrementa a
        sequência do
        snapshot.
        """

        self.sequence += (
            1
        )

        self.timestamp = (
            datetime.now()
        )

    def reset(
        self,
    ) -> None:
        """
        Limpa todas as
        métricas.
        """

        self.audio.reset()

        self.system.reset()

        self.sequence = (
            0
        )

        self.timestamp = (
            datetime.now()
        )

