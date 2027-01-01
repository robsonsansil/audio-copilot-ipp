"""
Audio Copilot 

Diagnóstico Geral.

Consolida todos os componentes
responsáveis pelo diagnóstico
de equalização.
"""

from __future__ import annotations

from enum import Enum

from equalization_diagnostic.analyzer import (
    EqualizationAnalyzer,
)
from equalization_diagnostic.profile_comparator import (
    ProfileComparator,
)
from equalization_diagnostic.parameter_comparator import (
    ParameterComparator,
)
from equalization_diagnostic.intelligent_recommendation_engine import (
    IntelligentRecommendationEngine,
)
from equalization_diagnostic.conformity_score import (
    ConformityScore,
)
from equalization_diagnostic.executive_summary import (
    ExecutiveSummary,
)
from equalization_diagnostic.issue_prioritizer import (
    IssuePrioritizer,
)
from equalization_diagnostic.diagnostic_report import (
    DiagnosticReport,
)


class GeneralDiagnostic:
    """
    Orquestrador do diagnóstico geral.

    Esta classe representa o ponto
    único de entrada para o sistema
    de diagnóstico da equalização.
    """

    def __init__(self) -> None:

        self.analyzer = EqualizationAnalyzer()

        self.profile_comparator = (
            ProfileComparator()
        )

        self.parameter_comparator = (
            ParameterComparator()
        )

        self.recommendation_engine = (
            IntelligentRecommendationEngine()
        )

        self.conformity_score = (
            ConformityScore()
        )

        self.executive_summary = (
            ExecutiveSummary()
        )

        self.issue_prioritizer = (
            IssuePrioritizer()
        )

        self.diagnostic_report = (
            DiagnosticReport()
        )

    def analyze(
        self,
        channel,
        profile_name: str,
    ) -> dict:
        """
        Executa o diagnóstico geral.

        Consolida score, resumo,
        prioridades e relatório.
        """

        analysis = self.analyzer.analyze(
            channel,
        )

        issues = []

        priorities = []

        recommendations = []

        if hasattr(
            analysis,
            "issues",
        ):

            for issue in analysis.issues:

                recommendation = (
                    issue.recommendation
                )

                recommendation_name = None

                if recommendation is not None:

                    if isinstance(
                        recommendation,
                        Enum,
                    ):
                        recommendation_name = (
                            recommendation.name
                        )

                        recommendation_text = (
                            recommendation.value
                        )

                    else:

                        recommendation_name = str(
                            recommendation
                        )

                        recommendation_text = str(
                            recommendation
                        )

                    recommendations.append(
                        recommendation_text
                    )

                priorities.append(
                    self.issue_prioritizer.prioritize(
                        recommendation_name
                    )
                )

                issues.append(
                    {
                        "title": issue.title,
                        "description": issue.description,
                        "severity": issue.severity,
                        "recommendation": recommendation,
                    }
                )

        score = self.conformity_score.calculate(
            gain_ok=analysis.gain_ok,
            frequency_ok=analysis.frequency_ok,
            q_ok=analysis.q_ok,
            hpf_ok=analysis.hpf_ok,
            lpf_ok=analysis.lpf_ok,
        )

        summary = (
            self.executive_summary.generate(
                score=score,
                recommendations=recommendations,
                issues=issues,
                priorities=priorities,
            )
        )

        report = (
            self.diagnostic_report.generate(
                gain_ok=analysis.gain_ok,
                frequency_ok=analysis.frequency_ok,
                q_ok=analysis.q_ok,
                hpf_ok=analysis.hpf_ok,
                lpf_ok=analysis.lpf_ok,
                recommendations=recommendations,
                issues=[
                    getattr(
                        issue.recommendation,
                        "name",
                        "NONE",
                    )
                    for issue in analysis.issues
                ],
            )
        )

        return {
            "analysis": analysis,
            "profile_name": profile_name,
            "profile": None,
            "issues": issues,
            "recommendations": recommendations,
            "score": score,
            "summary": summary,
            "priorities": priorities,
            "report": report,
        }

