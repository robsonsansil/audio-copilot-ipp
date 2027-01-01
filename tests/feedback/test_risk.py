"""
Audio Copilot 

Testes do enum Risk.
"""

from feedback.risk import Risk


def test_low_value():
    """
    Deve possuir o valor LOW.
    """

    assert Risk.LOW.value == "low"


def test_medium_value():
    """
    Deve possuir o valor MEDIUM.
    """

    assert Risk.MEDIUM.value == "medium"


def test_high_value():
    """
    Deve possuir o valor HIGH.
    """

    assert Risk.HIGH.value == "high"


def test_critical_value():
    """
    Deve possuir o valor CRITICAL.
    """

    assert Risk.CRITICAL.value == "critical"


def test_total_levels():
    """
    Deve possuir quatro níveis de risco.
    """

    assert len(Risk) == 4


def test_names():
    """
    Deve possuir os nomes esperados.
    """

    assert Risk.LOW.name == "LOW"
    assert Risk.MEDIUM.name == "MEDIUM"
    assert Risk.HIGH.name == "HIGH"
    assert Risk.CRITICAL.name == "CRITICAL"



