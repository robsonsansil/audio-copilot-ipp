"""
Audio Copilot 

Resultado do diagnóstico de compressão.
"""

from __future__ import annotations

from compression_diagnostic.issue import CompressionIssue
from compression_diagnostic.severity import CompressionSeverity


class CompressionResult:
    """
    Armazena o resultado do diagnóstico de compressão.
    """

    def __init__(self) -> None:
        self._issues: list[CompressionIssue] = []

    @property
    def issues(self) -> list[CompressionIssue]:
        """
        Retorna todas as inconsistências.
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
    def highest_severity(self) -> CompressionSeverity:
        """
        Retorna a maior severidade encontrada.
        """

        if not self._issues:
            return CompressionSeverity.OK

        return max(
            issue.severity
            for issue in self._issues
        )

    def add_issue(
        self,
        issue: CompressionIssue,
    ) -> None:
        """
        Adiciona uma inconsistência ao resultado.
        """
        self._issues.append(issue)

