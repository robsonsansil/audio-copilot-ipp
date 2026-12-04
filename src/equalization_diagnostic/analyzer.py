"""
Audio Copilot IPP

Analisador do diagnóstico de equalização.
"""

from equalization_diagnostic.issue import (
    EqualizationIssue,
)
from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)
from equalization_diagnostic.result import (
    EqualizationResult,
)
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


class EqualizationAnalyzer:
    """
    Responsável por analisar a configuração
    de equalização de um canal.
    """

    def _add_warning(
        self,
        result: EqualizationResult,
        *,
        title: str,
        description: str,
        recommendation: EqualizationRecommendation,
    ) -> None:
        """
        Adiciona uma advertência ao resultado.
        """

        result.add_issue(
            EqualizationIssue(
                title=title,
                description=description,
                severity=EqualizationSeverity.WARNING,
                recommendation=recommendation,
            )
        )

    def analyze(
        self,
        channel,
    ) -> EqualizationResult:
        """
        Executa o diagnóstico de equalização.
        """

        result = EqualizationResult()

        #
        # Equalizador
        #

        equalizer = getattr(
            channel,
            "equalizer",
            None,
        )

        if equalizer is None:
            self._add_warning(
                result,
                title="Equalizador inexistente",
                description=(
                    "O canal não possui configuração "
                    "de equalização."
                ),
                recommendation=(
                    EqualizationRecommendation
                    .ENABLE_EQUALIZER
                ),
            )

            return result

        if not getattr(
            equalizer,
            "enabled",
            False,
        ):
            self._add_warning(
                result,
                title="Equalizador desabilitado",
                description=(
                    "O equalizador está desabilitado."
                ),
                recommendation=(
                    EqualizationRecommendation
                    .ENABLE_EQUALIZER
                ),
            )

            return result

        #
        # HPF
        #

        hpf = getattr(
            equalizer,
            "hpf",
            None,
        )

        if hpf is None:
            self._add_warning(
                result,
                title="HPF inexistente",
                description=(
                    "O equalizador não possui "
                    "configuração de HPF."
                ),
                recommendation=(
                    EqualizationRecommendation
                    .ENABLE_HPF
                ),
            )

            return result

        if not getattr(
            hpf,
            "enabled",
            False,
        ):
            self._add_warning(
                result,
                title="HPF desabilitado",
                description=(
                    "O filtro passa-altas está "
                    "desabilitado."
                ),
                recommendation=(
                    EqualizationRecommendation
                    .ENABLE_HPF
                ),
            )

        #
        # LPF
        #

        lpf = getattr(
            equalizer,
            "lpf",
            None,
        )

        if lpf is None:
            self._add_warning(
                result,
                title="LPF inexistente",
                description=(
                    "O equalizador não possui "
                    "configuração de LPF."
                ),
                recommendation=(
                    EqualizationRecommendation
                    .ENABLE_LPF
                ),
            )

            return result

        if not getattr(
            lpf,
            "enabled",
            False,
        ):
            self._add_warning(
                result,
                title="LPF desabilitado",
                description=(
                    "O filtro passa-baixas está "
                    "desabilitado."
                ),
                recommendation=(
                    EqualizationRecommendation
                    .ENABLE_LPF
                ),
            )

        return result