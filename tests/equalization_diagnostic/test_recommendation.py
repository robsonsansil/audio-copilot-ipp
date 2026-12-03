"""
Testes para EqualizationRecommendation.
"""

from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)


def test_none():
    assert (
        EqualizationRecommendation.NONE.value
        == "Nenhuma ação necessária."
    )


def test_enable_equalizer():
    assert (
        EqualizationRecommendation.ENABLE_EQUALIZER.value
        == "Habilite o equalizador do canal."
    )


def test_disable_equalizer():
    assert (
        EqualizationRecommendation.DISABLE_EQUALIZER.value
        == "Desabilite o equalizador do canal."
    )


def test_enable_hpf():
    assert (
        EqualizationRecommendation.ENABLE_HPF.value
        == "Habilite o filtro passa-altas (HPF)."
    )


def test_adjust_hpf():
    assert (
        EqualizationRecommendation.ADJUST_HPF.value
        == "Ajuste a frequência do filtro HPF."
    )


def test_enable_lpf():
    assert (
        EqualizationRecommendation.ENABLE_LPF.value
        == "Habilite o filtro passa-baixas (LPF)."
    )


def test_adjust_lpf():
    assert (
        EqualizationRecommendation.ADJUST_LPF.value
        == "Ajuste a frequência do filtro LPF."
    )


def test_adjust_low_gain():
    assert (
        EqualizationRecommendation.ADJUST_LOW_GAIN.value
        == "Ajuste o ganho da banda Low."
    )


def test_adjust_low_frequency():
    assert (
        EqualizationRecommendation.ADJUST_LOW_FREQUENCY.value
        == "Ajuste a frequência da banda Low."
    )


def test_adjust_low_q():
    assert (
        EqualizationRecommendation.ADJUST_LOW_Q.value
        == "Ajuste o fator Q da banda Low."
    )


def test_adjust_low_mid_gain():
    assert (
        EqualizationRecommendation.ADJUST_LOW_MID_GAIN.value
        == "Ajuste o ganho da banda Low Mid."
    )


def test_adjust_low_mid_frequency():
    assert (
        EqualizationRecommendation.ADJUST_LOW_MID_FREQUENCY.value
        == "Ajuste a frequência da banda Low Mid."
    )


def test_adjust_low_mid_q():
    assert (
        EqualizationRecommendation.ADJUST_LOW_MID_Q.value
        == "Ajuste o fator Q da banda Low Mid."
    )


def test_adjust_high_mid_gain():
    assert (
        EqualizationRecommendation.ADJUST_HIGH_MID_GAIN.value
        == "Ajuste o ganho da banda High Mid."
    )


def test_adjust_high_mid_frequency():
    assert (
        EqualizationRecommendation.ADJUST_HIGH_MID_FREQUENCY.value
        == "Ajuste a frequência da banda High Mid."
    )


def test_adjust_high_mid_q():
    assert (
        EqualizationRecommendation.ADJUST_HIGH_MID_Q.value
        == "Ajuste o fator Q da banda High Mid."
    )


def test_adjust_high_gain():
    assert (
        EqualizationRecommendation.ADJUST_HIGH_GAIN.value
        == "Ajuste o ganho da banda High."
    )


def test_adjust_high_frequency():
    assert (
        EqualizationRecommendation.ADJUST_HIGH_FREQUENCY.value
        == "Ajuste a frequência da banda High."
    )


def test_adjust_high_q():
    assert (
        EqualizationRecommendation.ADJUST_HIGH_Q.value
        == "Ajuste o fator Q da banda High."
    )


def test_review_equalization():
    assert (
        EqualizationRecommendation.REVIEW_EQUALIZATION.value
        == "Revise toda a configuração da equalização."
    )


def test_string_representation():
    recommendation = (
        EqualizationRecommendation.REVIEW_EQUALIZATION
    )

    assert (
        str(recommendation)
        == "Revise toda a configuração da equalização."
    )