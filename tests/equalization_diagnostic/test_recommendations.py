"""
Testes para RecommendationEngine.
"""

from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)
from equalization_diagnostic.recommendation_engine import (
    RecommendationEngine,
)


def test_engine_creation():
    """
    Deve criar o RecommendationEngine.
    """

    engine = RecommendationEngine()

    assert engine is not None


def test_none_recommendation():
    """
    Deve retornar o texto da recomendação NONE.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.NONE
    )

    assert (
        result
        == "Nenhuma ação necessária."
    )


def test_enable_equalizer():
    """
    Deve retornar a recomendação para
    habilitar o equalizador.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.ENABLE_EQUALIZER
    )

    assert (
        result
        == "Habilite o equalizador do canal."
    )


def test_enable_hpf():
    """
    Deve retornar a recomendação para
    habilitar o HPF.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.ENABLE_HPF
    )

    assert (
        result
        == "Habilite o filtro passa-altas (HPF)."
    )


def test_enable_lpf():
    """
    Deve retornar a recomendação para
    habilitar o LPF.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.ENABLE_LPF
    )

    assert (
        result
        == "Habilite o filtro passa-baixas (LPF)."
    )


def test_adjust_low_gain():
    """
    Deve retornar a recomendação para
    ajustar o ganho da banda Low.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.ADJUST_LOW_GAIN
    )

    assert (
        result
        == "Ajuste o ganho da banda Low."
    )


def test_adjust_low_mid_gain():
    """
    Deve retornar a recomendação para
    ajustar o ganho da banda Low Mid.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.ADJUST_LOW_MID_GAIN
    )

    assert (
        result
        == "Ajuste o ganho da banda Low Mid."
    )


def test_adjust_high_mid_gain():
    """
    Deve retornar a recomendação para
    ajustar o ganho da banda High Mid.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.ADJUST_HIGH_MID_GAIN
    )

    assert (
        result
        == "Ajuste o ganho da banda High Mid."
    )


def test_adjust_high_gain():
    """
    Deve retornar a recomendação para
    ajustar o ganho da banda High.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.ADJUST_HIGH_GAIN
    )

    assert (
        result
        == "Ajuste o ganho da banda High."
    )


def test_review_equalization():
    """
    Deve retornar a recomendação para
    revisar toda a equalização.
    """

    engine = RecommendationEngine()

    result = engine.get_recommendation(
        EqualizationRecommendation.REVIEW_EQUALIZATION
    )

    assert (
        result
        == "Revise toda a configuração da equalização."
    )


