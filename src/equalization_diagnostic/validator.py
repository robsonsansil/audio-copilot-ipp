"""
Audio Copilot 

Validador principal do diagnóstico
de equalização.
"""

from equalization_diagnostic.analyzer import (
    EqualizationAnalyzer,
)
from equalization_diagnostic.recommendation_engine import (
    RecommendationEngine,
)
from equalization_diagnostic.result import (
    EqualizationResult,
)


class EqualizationValidator:
    """
    Executa a validação completa
    da equalização de um canal.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa os componentes
        utilizados na validação.
        """

        self._analyzer = (
            EqualizationAnalyzer()
        )

        self._recommendation_engine = (
            RecommendationEngine()
        )

    @property
    def analyzer(
        self,
    ) -> EqualizationAnalyzer:
        """
        Retorna o analisador de
        equalização.
        """

        return self._analyzer

    @property
    def recommendation_engine(
        self,
    ) -> RecommendationEngine:
        """
        Retorna o mecanismo de
        recomendações.
        """

        return self._recommendation_engine

    def validate(
        self,
        channel,
    ) -> EqualizationResult:
        """
        Executa a validação completa
        de um canal.
        """

        result = self.analyzer.analyze(
            channel,
        )

        return result

