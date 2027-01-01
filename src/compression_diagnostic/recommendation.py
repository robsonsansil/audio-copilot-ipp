"""
Audio Copilot 

Recomendações do diagnóstico de compressão.
"""

from enum import Enum


class CompressionRecommendation(str, Enum):
    """
    Recomendações geradas pelo diagnóstico de compressão.
    """

    NONE = "Nenhuma ação necessária."

    CONFIGURE_COMPRESSOR = (
        "Configure o compressor para este canal."
    )

    ENABLE_COMPRESSOR = (
        "Habilite o compressor (desative o bypass)."
    )

    ADJUST_THRESHOLD = (
        "Ajuste o threshold de acordo com a dinâmica do sinal."
    )

    ADJUST_RATIO = (
        "Configure um ratio adequado para o instrumento ou voz."
    )

    ADJUST_ATTACK = (
        "Ajuste o tempo de attack para preservar os transientes."
    )

    ADJUST_RELEASE = (
        "Ajuste o tempo de release para evitar bombeamento."
    )

    ADJUST_MAKEUP_GAIN = (
        "Revise o Makeup Gain após a compressão."
    )

    REVIEW_CONFIGURATION = (
        "Revise toda a configuração do compressor."
    )

    def __str__(self) -> str:
        """
        Retorna a recomendação em formato textual.
        """

        return self.value

