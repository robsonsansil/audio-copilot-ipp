"""
Testes para IntelligentRecommendationEngine.
"""

from equalization_diagnostic.intelligent_recommendation_engine import (
    IntelligentRecommendationEngine,
)
from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)


def test_engine_creation():
    """
    Deve criar o IntelligentRecommendationEngine.
    """

    engine = IntelligentRecommendationEngine()

    assert engine is not None


def test_no_recommendations():
    """
    Quando todos os parâmetros estiverem
    corretos deve retornar NONE.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate()

    assert len(result) == 1

    assert (
        result[0]
        == EqualizationRecommendation.NONE
    )


def test_gain_recommendation():
    """
    Deve recomendar ajuste de ganho.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        gain_ok=False,
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_GAIN
        in result
    )


def test_frequency_recommendation():
    """
    Deve recomendar ajuste
    de frequência.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        frequency_ok=False,
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_FREQUENCY
        in result
    )


def test_q_recommendation():
    """
    Deve recomendar ajuste
    do fator Q.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        q_ok=False,
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_Q
        in result
    )


def test_hpf_recommendation():
    """
    Deve recomendar habilitar
    o HPF.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        hpf_ok=False,
    )

    assert (
        EqualizationRecommendation.ENABLE_HPF
        in result
    )


def test_lpf_recommendation():
    """
    Deve recomendar habilitar
    o LPF.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        lpf_ok=False,
    )

    assert (
        EqualizationRecommendation.ENABLE_LPF
        in result
    )


def test_multiple_recommendations():
    """
    Deve retornar várias
    recomendações quando
    houver múltiplos desvios.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        gain_ok=False,
        frequency_ok=False,
        q_ok=False,
    )

    assert len(result) == 3

    assert (
        EqualizationRecommendation.ADJUST_LOW_GAIN
        in result
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_FREQUENCY
        in result
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_Q
        in result
    )


def test_all_recommendations():
    """
    Deve retornar todas as
    recomendações possíveis.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        gain_ok=False,
        frequency_ok=False,
        q_ok=False,
        hpf_ok=False,
        lpf_ok=False,
    )

    assert len(result) == 5

    assert (
        EqualizationRecommendation.ADJUST_LOW_GAIN
        in result
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_FREQUENCY
        in result
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_Q
        in result
    )

    assert (
        EqualizationRecommendation.ENABLE_HPF
        in result
    )

    assert (
        EqualizationRecommendation.ENABLE_LPF
        in result
    )


def test_none_not_returned_with_errors():
    """
    Quando existir alguma
    recomendação, NONE não
    deve ser retornado.
    """

    engine = IntelligentRecommendationEngine()

    result = engine.generate(
        gain_ok=False,
    )

    assert (
        EqualizationRecommendation.NONE
        not in result
    )