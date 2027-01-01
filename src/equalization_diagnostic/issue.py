"""
Audio Copilot 

Representa uma inconsistência encontrada no
diagnóstico de equalização.
"""

from dataclasses import dataclass
from typing import Any

from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


@dataclass(slots=True)
class EqualizationIssue:
    """
    Representa uma inconsistência identificada durante
    a análise da equalização.
    """

    title: str
    description: str
    severity: EqualizationSeverity
    recommendation: EqualizationRecommendation

    current_value: Any | None = None
    expected_value: Any | None = None

    def __str__(self) -> str:
        """
        Retorna uma representação textual da
        inconsistência.
        """

        return (
            f"[{self.severity.name}] "
            f"{self.title}: "
            f"{self.description}"
        )

