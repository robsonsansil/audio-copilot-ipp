"""
Audio Copilot

Métricas de
áudio
monitoradas.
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
class AudioMetrics:
    """
    Conjunto das
    métricas de
    áudio.
    """

    peak: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Peak",
            category=MetricCategory.AUDIO,
            unit="dBFS",
        ),
    )

    rms: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="RMS",
            category=MetricCategory.AUDIO,
            unit="dBFS",
        ),
    )

    headroom: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Headroom",
            category=MetricCategory.AUDIO,
            unit="dB",
        ),
    )

    clipping: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Clipping",
            category=MetricCategory.AUDIO,
            unit="bool",
        ),
    )

    overload: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Overload",
            category=MetricCategory.AUDIO,
            unit="bool",
        ),
    )

    silence: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Silêncio",
            category=MetricCategory.AUDIO,
            unit="bool",
        ),
    )

    signal_noise_ratio: MetricRecord = field(
        default_factory=lambda: MetricRecord(
            name="Relação Sinal/Ruído",
            category=MetricCategory.AUDIO,
            unit="dB",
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
            self.peak,
            self.rms,
            self.headroom,
            self.clipping,
            self.overload,
            self.silence,
            self.signal_noise_ratio,
        ]

    @property
    def total_metrics(
        self,
    ) -> int:
        """
        Quantidade de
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
        Indica se há
        alerta.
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
        Indica se há
        condição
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
            metric.value = (
                0.0
            )

            metric.level = (
                MetricLevel.NORMAL
            )

            metric.description = (
                ""
            )

