"""
Audio Copilot 

Representa uma inconsistência encontrada no diagnóstico
de compressão.
"""

from dataclasses import dataclass

from compression_diagnostic.recommendation import (
    CompressionRecommendation,
)
from compression_diagnostic.severity import CompressionSeverity


@dataclass(slots=True)
class CompressionIssue:
    """
    Representa uma inconsistência identificada durante a
    análise do compressor.
    """

    title: str
    description: str
    severity: CompressionSeverity
    recommendation: CompressionRecommendation

    def __str__(self) -> str:
        """
        Retorna uma representação textual da inconsistência.
        """

        return (
            f"[{self.severity.name}] "
            f"{self.title}: "
            f"{self.description}"
        )

