"""
Audio Copilot

Engine principal
do sistema de
métricas.
"""

from __future__ import annotations

from metrics_engine.audio_metrics import (
    AudioMetrics,
)
from metrics_engine.metrics_snapshot import (
    MetricsSnapshot,
)
from metrics_engine.system_metrics import (
    SystemMetrics,
)


class MetricsEngine:
    """
    Coordena todas as
    métricas do
    sistema.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        engine.
        """

        self._snapshot = (
            MetricsSnapshot()
        )

    @property
    def snapshot(
        self,
    ) -> MetricsSnapshot:
        """
        Retorna o
        snapshot
        atual.
        """

        return (
            self._snapshot
        )

    @property
    def audio(
        self,
    ) -> AudioMetrics:
        """
        Retorna as
        métricas de
        áudio.
        """

        return (
            self._snapshot.audio
        )

    @property
    def system(
        self,
    ) -> SystemMetrics:
        """
        Retorna as
        métricas do
        sistema.
        """

        return (
            self._snapshot.system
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

        return (
            self._snapshot.has_warning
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

        return (
            self._snapshot.has_critical
        )

    @property
    def total_metrics(
        self,
    ) -> int:
        """
        Retorna o total
        de métricas
        monitoradas.
        """

        return (
            self._snapshot.total_metrics
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia todas
        as métricas.
        """

        self._snapshot.reset()

    def clear(
        self,
    ) -> None:
        """
        Alias para
        reset().
        """

        self.reset()

