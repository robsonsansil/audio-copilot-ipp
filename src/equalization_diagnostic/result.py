"""
Audio Copilot IPP

Resultado do diagnóstico de equalização.
"""

from __future__ import annotations

from equalization_diagnostic.issue import EqualizationIssue
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


class EqualizationResult:
    """
    Armazena o resultado do diagnóstico
    de equalização.
    """

    def __init__(self) -> None:
        self._issues: list[EqualizationIssue] = []

    @property
    def issues(self) -> list[EqualizationIssue]:
        """
        Retorna todas as inconsistências
        encontradas.
        """

        return self._issues

    @property
    def issue_count(self) -> int:
        """
        Retorna a quantidade de inconsistências.
        """

        return len(self._issues)

    @property
    def has_issues(self) -> bool:
        """
        Indica se existem inconsistências.
        """

        return self.issue_count > 0

    @property
    def highest_severity(self) -> EqualizationSeverity:
        """
        Retorna a maior severidade encontrada.
        """

        if not self._issues:
            return EqualizationSeverity.OK

        return max(
            issue.severity
            for issue in self._issues
        )

    def add_issue(
        self,
        issue: EqualizationIssue,
    ) -> None:
        """
        Adiciona uma inconsistência ao resultado.
        """

        self._issues.append(issue)