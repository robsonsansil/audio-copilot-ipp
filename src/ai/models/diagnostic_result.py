from dataclasses import dataclass, field

from ai.enums.diagnostic_category import DiagnosticCategory
from ai.enums.severity import Severity
from ai.models.recommendation import Recommendation


@dataclass
class DiagnosticResult:
    """
    Resultado produzido por uma regra de diagnóstico.
    """

    title: str

    description: str

    category: DiagnosticCategory

    severity: Severity

    recommendations: list[Recommendation] = field(default_factory=list)

    passed: bool = False

    metadata: dict = field(default_factory=dict)

    def add_recommendation(self, recommendation: Recommendation) -> None:
        self.recommendations.append(recommendation)

    @property
    def has_recommendations(self) -> bool:
        return len(self.recommendations) > 0


