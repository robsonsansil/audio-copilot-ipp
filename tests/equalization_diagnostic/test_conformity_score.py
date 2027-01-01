"""
Testes para ConformityScore.
"""

from equalization_diagnostic.conformity_score import (
    ConformityScore,
)


def test_score_creation():
    """
    Deve criar o ConformityScore.
    """

    score = ConformityScore()

    assert score is not None


def test_score_100_percent():
    """
    Deve retornar 100%
    quando todos os parâmetros
    estiverem corretos.
    """

    score = ConformityScore()

    result = score.calculate()

    assert result == 100.0


def test_score_80_percent():
    """
    Deve retornar 80%
    quando apenas um parâmetro
    estiver incorreto.
    """

    score = ConformityScore()

    result = score.calculate(
        gain_ok=False,
    )

    assert result == 80.0


def test_score_60_percent():
    """
    Deve retornar 60%
    quando dois parâmetros
    estiverem incorretos.
    """

    score = ConformityScore()

    result = score.calculate(
        gain_ok=False,
        frequency_ok=False,
    )

    assert result == 60.0


def test_score_40_percent():
    """
    Deve retornar 40%
    quando três parâmetros
    estiverem incorretos.
    """

    score = ConformityScore()

    result = score.calculate(
        gain_ok=False,
        frequency_ok=False,
        q_ok=False,
    )

    assert result == 40.0


def test_score_20_percent():
    """
    Deve retornar 20%
    quando quatro parâmetros
    estiverem incorretos.
    """

    score = ConformityScore()

    result = score.calculate(
        gain_ok=False,
        frequency_ok=False,
        q_ok=False,
        hpf_ok=False,
    )

    assert result == 20.0


def test_score_0_percent():
    """
    Deve retornar 0%
    quando todos os parâmetros
    estiverem incorretos.
    """

    score = ConformityScore()

    result = score.calculate(
        gain_ok=False,
        frequency_ok=False,
        q_ok=False,
        hpf_ok=False,
        lpf_ok=False,
    )

    assert result == 0.0


def test_score_is_float():
    """
    O retorno deve ser
    do tipo float.
    """

    score = ConformityScore()

    result = score.calculate()

    assert isinstance(result, float)


def test_score_never_negative():
    """
    O score nunca deve
    ser negativo.
    """

    score = ConformityScore()

    result = score.calculate(
        gain_ok=False,
        frequency_ok=False,
        q_ok=False,
        hpf_ok=False,
        lpf_ok=False,
    )

    assert result >= 0.0


def test_score_never_above_100():
    """
    O score nunca deve
    ultrapassar 100%.
    """

    score = ConformityScore()

    result = score.calculate()

    assert result <= 100.0


