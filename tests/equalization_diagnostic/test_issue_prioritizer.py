"""
Testes para IssuePrioritizer.
"""

from equalization_diagnostic.issue_prioritizer import (
    IssuePrioritizer,
)


def test_prioritizer_creation():
    """
    Deve criar o IssuePrioritizer.
    """

    prioritizer = IssuePrioritizer()

    assert prioritizer is not None


def test_equalizer_is_critical():
    """
    Equalizador desabilitado deve
    possuir prioridade crítica.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "ENABLE_EQUALIZER"
    )

    assert result == "Crítica"


def test_hpf_is_high():
    """
    HPF deve possuir
    prioridade alta.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "ENABLE_HPF"
    )

    assert result == "Alta"


def test_lpf_is_high():
    """
    LPF deve possuir
    prioridade alta.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "ENABLE_LPF"
    )

    assert result == "Alta"


def test_low_gain_is_medium():
    """
    Ajuste de Low deve possuir
    prioridade média.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "ADJUST_LOW_GAIN"
    )

    assert result == "Média"


def test_low_mid_gain_is_medium():
    """
    Ajuste de Low Mid deve possuir
    prioridade média.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "ADJUST_LOW_MID_GAIN"
    )

    assert result == "Média"


def test_high_mid_gain_is_medium():
    """
    Ajuste de High Mid deve possuir
    prioridade média.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "ADJUST_HIGH_MID_GAIN"
    )

    assert result == "Média"


def test_high_gain_is_medium():
    """
    Ajuste de High deve possuir
    prioridade média.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "ADJUST_HIGH_GAIN"
    )

    assert result == "Média"


def test_review_equalization_is_low():
    """
    Revisão completa deve possuir
    prioridade baixa.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "REVIEW_EQUALIZATION"
    )

    assert result == "Baixa"


def test_unknown_issue_is_low():
    """
    Problemas desconhecidos devem
    receber prioridade baixa.
    """

    prioritizer = IssuePrioritizer()

    result = prioritizer.prioritize(
        "UNKNOWN"
    )

    assert result == "Baixa"


