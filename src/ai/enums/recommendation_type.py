from enum import Enum


class RecommendationType(Enum):
    """
    Tipo de recomendação gerada pela Engine.
    """

    INFORMATION = "information"

    WARNING = "warning"

    ADJUSTMENT = "adjustment"

    CORRECTION = "correction"

    OPTIMIZATION = "optimization"

    BEST_PRACTICE = "best_practice"

    @property
    def label(self) -> str:
        labels = {
            RecommendationType.INFORMATION: "Informação",
            RecommendationType.WARNING: "Aviso",
            RecommendationType.ADJUSTMENT: "Ajuste",
            RecommendationType.CORRECTION: "Correção",
            RecommendationType.OPTIMIZATION: "Otimização",
            RecommendationType.BEST_PRACTICE: "Boa prática",
        }

        return labels[self]


