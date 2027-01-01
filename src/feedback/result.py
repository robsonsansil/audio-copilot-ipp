"""
Audio Copilot 
Feedback Result

Representa o resultado do diagnóstico de microfonia.
"""

from dataclasses import dataclass, field

from feedback.recommendation import Recommendation
from feedback.risk import Risk
from feedback.severity import Severity
from feedback.frequency import Frequency


@dataclass(slots=True)
class FeedbackResult:
    """
    Resultado do diagnóstico de microfonia.
    """

    risk: Risk = Risk.LOW

    severity: Severity = Severity.LOW

    frequency: Frequency | None = None

    recommendations: list[Recommendation] = field(
        default_factory=list
    )

    def add_recommendation(
        self,
        recommendation: Recommendation,
    ) -> None:
        """
        Adiciona uma recomendação ao diagnóstico.
        """
        self.recommendations.append(
            recommendation
        )

    @property
    def has_recommendations(self) -> bool:
        """
        Indica se existem recomendações.
        """
        return len(self.recommendations) > 0

    @property
    def total_recommendations(self) -> int:
        """
        Retorna a quantidade de recomendações.
        """
        return len(self.recommendations)

    def clear(self) -> None:
        """
        Remove todas as recomendações.
        """

        self.recommendations.clear()
        self.frequency = None
        self.risk = Risk.LOW
        self.severity = Severity.LOW


