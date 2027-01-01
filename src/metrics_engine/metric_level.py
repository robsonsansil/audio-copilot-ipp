"""
Audio Copilot

Níveis de
criticidade das
métricas.
"""

from __future__ import annotations

from enum import Enum


class MetricLevel(
    str,
    Enum,
):
    """
    Representa o
    nível de uma
    métrica.
    """

    NORMAL = (
        "normal"
    )

    INFO = (
        "info"
    )

    WARNING = (
        "warning"
    )

    CRITICAL = (
        "critical"
    )

    EMERGENCY = (
        "emergency"
    )

    def is_normal(
        self,
    ) -> bool:
        """
        Indica se a
        métrica está
        normal.
        """

        return (
            self
            == MetricLevel.NORMAL
        )

    def is_info(
        self,
    ) -> bool:
        """
        Indica se a
        métrica possui
        informação.
        """

        return (
            self
            == MetricLevel.INFO
        )

    def is_warning(
        self,
    ) -> bool:
        """
        Indica se a
        métrica está
        em alerta.
        """

        return (
            self
            == MetricLevel.WARNING
        )

    def is_critical(
        self,
    ) -> bool:
        """
        Indica se a
        métrica está
        crítica.
        """

        return (
            self
            == MetricLevel.CRITICAL
        )

    def is_emergency(
        self,
    ) -> bool:
        """
        Indica se a
        métrica está
        em emergência.
        """

        return (
            self
            == MetricLevel.EMERGENCY
        )

    @property
    def priority(
        self,
    ) -> int:
        """
        Prioridade
        numérica do
        nível.
        """

        priorities = {
            MetricLevel.NORMAL: 0,
            MetricLevel.INFO: 1,
            MetricLevel.WARNING: 2,
            MetricLevel.CRITICAL: 3,
            MetricLevel.EMERGENCY: 4,
        }

        return (
            priorities[
                self
            ]
        )

    def is_higher_than(
        self,
        other: "MetricLevel",
    ) -> bool:
        """
        Indica se este
        nível é maior
        que outro.
        """

        return (
            self.priority
            > other.priority
        )

    def is_lower_than(
        self,
        other: "MetricLevel",
    ) -> bool:
        """
        Indica se este
        nível é menor
        que outro.
        """

        return (
            self.priority
            < other.priority
        )

