"""
Audio Copilot 

Resultado do diagnóstico
de equalização.
"""

from __future__ import annotations

from equalization_diagnostic.issue import (
    EqualizationIssue,
)
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


class EqualizationResult:
    """
    Armazena o resultado do
    diagnóstico de equalização.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa um resultado
        vazio do diagnóstico.
        """

        self._issues: list[
            EqualizationIssue
        ] = []

        #
        # Estado de conformidade.
        #

        self.gain_ok = True

        self.frequency_ok = True

        self.q_ok = True

        self.hpf_ok = True

        self.lpf_ok = True

    @property
    def issues(
        self,
    ) -> list[
        EqualizationIssue
    ]:
        """
        Retorna todas as
        inconsistências encontradas.
        """

        return self._issues

    @property
    def issue_count(
        self,
    ) -> int:
        """
        Retorna a quantidade de
        inconsistências.
        """

        return len(
            self._issues
        )

    @property
    def has_issues(
        self,
    ) -> bool:
        """
        Indica se existem
        inconsistências.
        """

        return (
            self.issue_count > 0
        )

    @property
    def highest_severity(
        self,
    ) -> EqualizationSeverity:
        """
        Retorna a maior severidade
        encontrada.
        """

        if not self._issues:

            return (
                EqualizationSeverity.OK
            )

        return max(
            issue.severity
            for issue in self._issues
        )

    def add_issue(
        self,
        issue: EqualizationIssue,
    ) -> None:
        """
        Adiciona uma
        inconsistência ao resultado.
        """

        self._issues.append(
            issue
        )

