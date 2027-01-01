"""
Audio Copilot 

Testes da enumeração CompressionRecommendation.
"""

from compression_diagnostic.recommendation import (
    CompressionRecommendation,
)


def test_none():
    """
    Deve possuir a recomendação NONE.
    """

    assert (
        CompressionRecommendation.NONE.value
        == "Nenhuma ação necessária."
    )


def test_configure_compressor():
    """
    Deve recomendar configurar o compressor.
    """

    assert (
        CompressionRecommendation.CONFIGURE_COMPRESSOR.value
        == "Configure o compressor para este canal."
    )


def test_enable_compressor():
    """
    Deve recomendar habilitar o compressor.
    """

    assert (
        CompressionRecommendation.ENABLE_COMPRESSOR.value
        == "Habilite o compressor (desative o bypass)."
    )


def test_adjust_threshold():
    """
    Deve recomendar ajuste de threshold.
    """

    assert (
        CompressionRecommendation.ADJUST_THRESHOLD.value
        == "Ajuste o threshold de acordo com a dinâmica do sinal."
    )


def test_adjust_ratio():
    """
    Deve recomendar ajuste de ratio.
    """

    assert (
        CompressionRecommendation.ADJUST_RATIO.value
        == "Configure um ratio adequado para o instrumento ou voz."
    )


def test_adjust_attack():
    """
    Deve recomendar ajuste de attack.
    """

    assert (
        CompressionRecommendation.ADJUST_ATTACK.value
        == "Ajuste o tempo de attack para preservar os transientes."
    )


def test_adjust_release():
    """
    Deve recomendar ajuste de release.
    """

    assert (
        CompressionRecommendation.ADJUST_RELEASE.value
        == "Ajuste o tempo de release para evitar bombeamento."
    )


def test_adjust_makeup_gain():
    """
    Deve recomendar ajuste de Makeup Gain.
    """

    assert (
        CompressionRecommendation.ADJUST_MAKEUP_GAIN.value
        == "Revise o Makeup Gain após a compressão."
    )


def test_review_configuration():
    """
    Deve recomendar revisão completa da configuração.
    """

    assert (
        CompressionRecommendation.REVIEW_CONFIGURATION.value
        == "Revise toda a configuração do compressor."
    )


def test_string_representation():
    """
    __str__ deve retornar o texto da recomendação.
    """

    recommendation = CompressionRecommendation.ADJUST_RATIO

    assert (
        str(recommendation)
        == "Configure um ratio adequado para o instrumento ou voz."
    )


def test_total_number_of_recommendations():
    """
    Deve possuir exatamente nove recomendações.
    """

    assert len(CompressionRecommendation) == 9


