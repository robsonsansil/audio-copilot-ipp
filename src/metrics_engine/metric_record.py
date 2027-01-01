"""
Audio Copilot

Registro de uma
métrica coletada
pelo Metrics
Engine.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)

from metrics_engine.metric_category import (
    MetricCategory,
)
from metrics_engine.metric_level import (
    MetricLevel,
)


@dataclass(
    slots=True,
)
class MetricRecord:
    """
    Representa uma
    métrica coletada
    pelo sistema.
    """

    name: str = (
        ""
    )

    category: MetricCategory = (
        MetricCategory.SYSTEM
    )

    value: float = (
        0.0
    )

    unit: str = (
        ""
    )

    level: MetricLevel = (
        MetricLevel.NORMAL
    )

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    description: str = (
        ""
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
            self.level.is_normal()
        )

    def is_info(
        self,
    ) -> bool:
        """
        Indica se a
        métrica é
        informativa.
        """

        return (
            self.level.is_info()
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
            self.level.is_warning()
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
            self.level.is_critical()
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
            self.level.is_emergency()
        )

    def is_audio(
        self,
    ) -> bool:
        """
        Indica se a
        métrica é de
        áudio.
        """

        return (
            self.category.is_audio()
        )

    def is_system(
        self,
    ) -> bool:
        """
        Indica se a
        métrica é do
        sistema.
        """

        return (
            self.category.is_system()
        )

    def update(
        self,
        value: float,
        level: MetricLevel | None = None,
    ) -> None:
        """
        Atualiza o
        valor da
        métrica.
        """

        self.value = (
            value
        )

        if (
            level
            is not None
        ):
            self.level = (
                level
            )

        self.timestamp = (
            datetime.now()
        )

