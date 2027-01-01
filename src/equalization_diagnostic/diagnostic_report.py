"""
Audio Copilot 

Relatório consolidado
do diagnóstico.
"""

from equalization_diagnostic.conformity_score import (
    ConformityScore,
)
from equalization_diagnostic.executive_summary import (
    ExecutiveSummary,
)
from equalization_diagnostic.issue_prioritizer import (
    IssuePrioritizer,
)


class DiagnosticReport:
    """
    Consolida todas as informações
    do diagnóstico em um único
    relatório.
    """

    def __init__(self):
        self.score_engine = ConformityScore()
        self.summary_engine = ExecutiveSummary()
        self.prioritizer = IssuePrioritizer()

    def generate(
        self,
        gain_ok: bool = True,
        frequency_ok: bool = True,
        q_ok: bool = True,
        hpf_ok: bool = True,
        lpf_ok: bool = True,
        recommendations: list[str] | None = None,
        issues: list[str] | None = None,
    ) -> dict:
        """
        Gera o relatório consolidado.
        """

        if recommendations is None:
            recommendations = []

        if issues is None:
            issues = []

        score = self.score_engine.calculate(
            gain_ok=gain_ok,
            frequency_ok=frequency_ok,
            q_ok=q_ok,
            hpf_ok=hpf_ok,
            lpf_ok=lpf_ok,
        )

        priorities = [
            self.prioritizer.prioritize(issue)
            for issue in issues
        ]

        summary = self.summary_engine.generate(
            score=score,
            recommendations=recommendations,
        )

        return {
            "score": score,
            "summary": summary,
            "issues": issues,
            "priorities": priorities,
            "recommendations": recommendations,
        }

