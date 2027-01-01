"""
Audio Copilot

Calculadora de
métricas do
sistema.
"""

from __future__ import annotations

from metrics_engine.audio_metrics import (
    AudioMetrics,
)
from metrics_engine.metric_level import (
    MetricLevel,
)
from metrics_engine.metrics_snapshot import (
    MetricsSnapshot,
)
from metrics_engine.system_metrics import (
    SystemMetrics,
)


class MetricsCalculator:
    """
    Responsável por
    atualizar as
    métricas do
    sistema.
    """

    def create_snapshot(
        self,
    ) -> MetricsSnapshot:
        """
        Cria um novo
        snapshot.
        """

        return (
            MetricsSnapshot()
        )

    def update_audio(
        self,
        metrics: AudioMetrics,
        *,
        peak: float | None = None,
        rms: float | None = None,
        headroom: float | None = None,
        clipping: bool | None = None,
        overload: bool | None = None,
        silence: bool | None = None,
        signal_noise_ratio: float | None = None,
    ) -> None:
        """
        Atualiza as
        métricas de
        áudio.
        """

        if peak is not None:
            metrics.peak.value = (
                peak
            )
            metrics.peak.level = (
                self._peak_level(
                    peak,
                )
            )

        if rms is not None:
            metrics.rms.value = (
                rms
            )

        if headroom is not None:
            metrics.headroom.value = (
                headroom
            )

        if clipping is not None:
            metrics.clipping.value = (
                clipping
            )
            metrics.clipping.level = (
                MetricLevel.CRITICAL
                if clipping
                else MetricLevel.NORMAL
            )

        if overload is not None:
            metrics.overload.value = (
                overload
            )
            metrics.overload.level = (
                MetricLevel.CRITICAL
                if overload
                else MetricLevel.NORMAL
            )

        if silence is not None:
            metrics.silence.value = (
                silence
            )
            metrics.silence.level = (
                MetricLevel.WARNING
                if silence
                else MetricLevel.NORMAL
            )

        if signal_noise_ratio is not None:
            metrics.signal_noise_ratio.value = (
                signal_noise_ratio
            )

    def update_system(
        self,
        metrics: SystemMetrics,
        *,
        cpu: float | None = None,
        memory: float | None = None,
        latency: float | None = None,
        read_time: float | None = None,
        sync_time: float | None = None,
        update_rate: float | None = None,
        connected_devices: int | None = None,
        communication_loss: bool | None = None,
    ) -> None:
        """
        Atualiza as
        métricas do
        sistema.
        """

        if cpu is not None:
            metrics.cpu.value = (
                cpu
            )
            metrics.cpu.level = (
                self._cpu_level(
                    cpu,
                )
            )

        if memory is not None:
            metrics.memory.value = (
                memory
            )
            metrics.memory.level = (
                self._memory_level(
                    memory,
                )
            )

        if latency is not None:
            metrics.latency.value = (
                latency
            )
            metrics.latency.level = (
                self._latency_level(
                    latency,
                )
            )

        if read_time is not None:
            metrics.read_time.value = (
                read_time
            )

        if sync_time is not None:
            metrics.sync_time.value = (
                sync_time
            )

        if update_rate is not None:
            metrics.update_rate.value = (
                update_rate
            )

        if connected_devices is not None:
            metrics.connected_devices.value = (
                connected_devices
            )

        if communication_loss is not None:
            metrics.communication_loss.value = (
                communication_loss
            )
            metrics.communication_loss.level = (
                MetricLevel.CRITICAL
                if communication_loss
                else MetricLevel.NORMAL
            )

    def _peak_level(
        self,
        value: float,
    ) -> MetricLevel:
        """
        Calcula o nível
        do Peak.
        """

        if value >= 0:
            return (
                MetricLevel.CRITICAL
            )

        if value >= -3:
            return (
                MetricLevel.WARNING
            )

        return (
            MetricLevel.NORMAL
        )

    def _cpu_level(
        self,
        value: float,
    ) -> MetricLevel:
        """
        Calcula o nível
        da CPU.
        """

        if value >= 95:
            return (
                MetricLevel.CRITICAL
            )

        if value >= 80:
            return (
                MetricLevel.WARNING
            )

        return (
            MetricLevel.NORMAL
        )

    def _memory_level(
        self,
        value: float,
    ) -> MetricLevel:
        """
        Calcula o nível
        da memória.
        """

        if value >= 95:
            return (
                MetricLevel.CRITICAL
            )

        if value >= 80:
            return (
                MetricLevel.WARNING
            )

        return (
            MetricLevel.NORMAL
        )

    def _latency_level(
        self,
        value: float,
    ) -> MetricLevel:
        """
        Calcula o nível
        da latência.
        """

        if value >= 100:
            return (
                MetricLevel.CRITICAL
            )

        if value >= 50:
            return (
                MetricLevel.WARNING
            )

        return (
            MetricLevel.NORMAL
        )

