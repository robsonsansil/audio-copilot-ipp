"""
Audio Copilot 

Define as recomendações geradas pelo
diagnóstico de equalização.
"""

from __future__ import annotations

from enum import Enum


class EqualizationRecommendation(Enum):
    """
    Recomendações possíveis para
    correção das configurações de
    equalização.
    """

    NONE = "Nenhuma ação necessária."

    ENABLE_EQUALIZER = (
        "Habilite o equalizador do canal."
    )

    DISABLE_EQUALIZER = (
        "Desabilite o equalizador do canal."
    )

    ENABLE_HPF = (
        "Habilite o filtro passa-altas (HPF)."
    )

    ADJUST_HPF = (
        "Ajuste a frequência do filtro HPF."
    )

    ENABLE_LPF = (
        "Habilite o filtro passa-baixas (LPF)."
    )

    ADJUST_LPF = (
        "Ajuste a frequência do filtro LPF."
    )

    ADJUST_LOW_GAIN = (
        "Ajuste o ganho da banda Low."
    )

    ADJUST_LOW_FREQUENCY = (
        "Ajuste a frequência da banda Low."
    )

    ADJUST_LOW_Q = (
        "Ajuste o fator Q da banda Low."
    )

    ADJUST_LOW_MID_GAIN = (
        "Ajuste o ganho da banda Low Mid."
    )

    ADJUST_LOW_MID_FREQUENCY = (
        "Ajuste a frequência da banda Low Mid."
    )

    ADJUST_LOW_MID_Q = (
        "Ajuste o fator Q da banda Low Mid."
    )

    ADJUST_HIGH_MID_GAIN = (
        "Ajuste o ganho da banda High Mid."
    )

    ADJUST_HIGH_MID_FREQUENCY = (
        "Ajuste a frequência da banda High Mid."
    )

    ADJUST_HIGH_MID_Q = (
        "Ajuste o fator Q da banda High Mid."
    )

    ADJUST_HIGH_GAIN = (
        "Ajuste o ganho da banda High."
    )

    ADJUST_HIGH_FREQUENCY = (
        "Ajuste a frequência da banda High."
    )

    ADJUST_HIGH_Q = (
        "Ajuste o fator Q da banda High."
    )

    REVIEW_EQUALIZATION = (
        "Revise toda a configuração da equalização."
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna a representação textual
        da recomendação.
        """

        return self.value

