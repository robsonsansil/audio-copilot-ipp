"""
Audio Copilot 

Analisador de compressão.
"""

from compression_diagnostic.issue import CompressionIssue
from compression_diagnostic.recommendation import (
    CompressionRecommendation,
)
from compression_diagnostic.result import CompressionResult
from compression_diagnostic.severity import CompressionSeverity


class CompressionAnalyzer:
    """
    Analisa a configuração do compressor de um canal.
    """

    def analyze(self, channel) -> CompressionResult:
        """
        Executa a análise da compressão.

        Parameters
        ----------
        channel
            Canal contendo a configuração do compressor.

        Returns
        -------
        CompressionResult
            Resultado da análise.
        """

        result = CompressionResult()

        compressor = getattr(channel, "compressor", None)

        if compressor is None:
            result.add_issue(
                CompressionIssue(
                    title="Compressor inexistente",
                    description="O canal não possui configuração de compressor.",
                    severity=CompressionSeverity.WARNING,
                    recommendation=CompressionRecommendation.CONFIGURE_COMPRESSOR,
                )
            )
            return result

        if getattr(compressor, "enabled", True) is False:
            result.add_issue(
                CompressionIssue(
                    title="Compressor desabilitado",
                    description="O compressor encontra-se em bypass.",
                    severity=CompressionSeverity.INFO,
                    recommendation=CompressionRecommendation.ENABLE_COMPRESSOR,
                )
            )

        threshold = getattr(compressor, "threshold", None)
        if threshold is None:
            result.add_issue(
                CompressionIssue(
                    title="Threshold não configurado",
                    description="Defina um threshold adequado para o canal.",
                    severity=CompressionSeverity.WARNING,
                    recommendation=CompressionRecommendation.ADJUST_THRESHOLD,
                )
            )

        ratio = getattr(compressor, "ratio", None)
        if ratio is None:
            result.add_issue(
                CompressionIssue(
                    title="Ratio não configurado",
                    description="Defina um ratio adequado.",
                    severity=CompressionSeverity.WARNING,
                    recommendation=CompressionRecommendation.ADJUST_RATIO,
                )
            )

        attack = getattr(compressor, "attack", None)
        if attack is None:
            result.add_issue(
                CompressionIssue(
                    title="Attack não configurado",
                    description="Configure o tempo de attack.",
                    severity=CompressionSeverity.INFO,
                    recommendation=CompressionRecommendation.ADJUST_ATTACK,
                )
            )

        release = getattr(compressor, "release", None)
        if release is None:
            result.add_issue(
                CompressionIssue(
                    title="Release não configurado",
                    description="Configure o tempo de release.",
                    severity=CompressionSeverity.INFO,
                    recommendation=CompressionRecommendation.ADJUST_RELEASE,
                )
            )

        return result

