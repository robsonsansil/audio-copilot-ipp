"""
Audio Copilot 

Testes do enum Severity.
"""

from feedback.severity import Severity


def test_low_value():
    """
    Deve possuir o valor LOW.
    """

    assert Severity.LOW.value == "low"


def test_moderate_value():
    """
    Deve possuir o valor MODERATE.
    """

    assert Severity.MODERATE.value == "moderate"


def test_severe_value():
    """
    Deve possuir o valor SEVERE.
    """

    assert Severity.SEVERE.value == "severe"


def test_extreme_value():
    """
    Deve possuir o valor EXTREME.
    """

    assert Severity.EXTREME.value == "extreme"


def test_total_levels():
    """
    Deve possuir quatro níveis de severidade.
    """

    assert len(Severity) == 4


def test_names():
    """
    Deve possuir os nomes esperados.
    """

    assert Severity.LOW.name == "LOW"
    assert Severity.MODERATE.name == "MODERATE"
    assert Severity.SEVERE.name == "SEVERE"
    assert Severity.EXTREME.name == "EXTREME"



