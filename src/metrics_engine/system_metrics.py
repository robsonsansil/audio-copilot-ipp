"""
Audio Copilot

Métricas de
infraestrutura do
sistema.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from metrics_engine.metric_category import (
    MetricCategory,
)
from metrics_engine.metric_level import (
    MetricLevel,
)
from metrics_engine.metric_record import (
    MetricRecord,
)


@dataclass(
    slots=True,
)
class SystemMetrics:
    """
    Armazena as
    métricas de
    infraestrutura.
    """

    cpu: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="CPU",
            category=MetricCategory.SYSTEM,
            unit="%",
        ),
    )

    memory: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Memory",
            category=MetricCategory.SYSTEM,
            unit="%",
        ),
    )

    latency: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Latency",
            category=MetricCategory.SYSTEM,
            unit="ms",
        ),
    )

    read_time: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Read Time",
            category=MetricCategory.SYSTEM,
            unit="ms",
        ),
    )

    sync_time: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Sync Time",
            category=MetricCategory.SYSTEM,
            unit="ms",
        ),
    )

    update_rate: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Update Rate",
            category=MetricCategory.SYSTEM,
            unit="Hz",
        ),
    )

    connected_devices: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Connected Devices",
            category=MetricCategory.SYSTEM,
            unit="devices",
        ),
    )

    communication_loss: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Communication Loss",
            category=MetricCategory.SYSTEM,
            value=False,
            unit="bool",
        ),
    )

    @property
    def all_metrics(
        self,
    ) -> list[
        MetricRecord
    ]:
        """
        Retorna todas
        as métricas.
        """

        return [
            self.cpu,
            self.memory,
            self.latency,
            self.read_time,
            self.sync_time,
            self.update_rate,
            self.connected_devices,
            self.communication_loss,
        ]

    @property
    def total_metrics(
        self,
    ) -> int:
        """
        Total de
        métricas.
        """

        return len(
            self.all_metrics,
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

    def reset(
        self,
    ) -> None:
        """
        Reinicia todas
        as métricas.
        """

        for metric in (
            self.all_metrics
        ):
            metric.level = (
                MetricLevel.NORMAL
            )

            if (
                metric
                is self.communication_loss
            ):
                metric.value = (
                    False
                )
            else:
                metric.value = (
                    0.0
                )

