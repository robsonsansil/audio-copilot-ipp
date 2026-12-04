"""
Audio Copilot IPP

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
    Responsável por executar a validação
    completa da equalização de um canal.
    """

    def __init__(self) -> None:
        """
        Inicializa os componentes do
        processo de validação.
        """

        self.analyzer = EqualizationAnalyzer()
        self.recommendation_engine = (
            RecommendationEngine()
        )

    def validate(
        self,
        channel,
    ) -> EqualizationResult:
        """
        Executa a validação completa
        do canal.
        """

        result = self.analyzer.analyze(
            channel,
        )

        #
        # Nesta primeira versão o
        # RecommendationEngine apenas
        # fornece o texto da recomendação.
        # Futuramente ele poderá enriquecer
        # o resultado automaticamente.
        #
        for issue in result.issues:
            self.recommendation_engine.get_recommendation(
                issue.recommendation
            )

        return result