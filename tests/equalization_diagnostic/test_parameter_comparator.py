"""
Testes para ParameterComparator.
"""

import pytest

from equalization_diagnostic.parameter_comparator import (
    ParameterComparator,
)


def test_comparator_creation():
    """
    Deve criar o ParameterComparator.
    """

    comparator = ParameterComparator()

    assert comparator is not None


# ==========================================================
# Comparação dos parâmetros (Etapa 5B)
# ==========================================================


def test_compare_gain_equal():
    comparator = ParameterComparator()

    result = comparator.compare_gain(
        current=2.0,
        expected=2.0,
    )

    assert result == 0.0


def test_compare_gain_different():
    comparator = ParameterComparator()

    result = comparator.compare_gain(
        current=4.0,
        expected=2.0,
    )

    assert result == 2.0


def test_compare_frequency_equal():
    comparator = ParameterComparator()

    result = comparator.compare_frequency(
        current=200.0,
        expected=200.0,
    )

    assert result == 0.0


def test_compare_frequency_different():
    comparator = ParameterComparator()

    result = comparator.compare_frequency(
        current=250.0,
        expected=200.0,
    )

    assert result == 50.0


def test_compare_q_equal():
    comparator = ParameterComparator()

    result = comparator.compare_q(
        current=1.2,
        expected=1.2,
    )

    assert result == 0.0


def test_compare_q_different():
    comparator = ParameterComparator()

    result = comparator.compare_q(
        current=1.8,
        expected=1.2,
    )

    assert result == pytest.approx(0.6)


def test_compare_hpf_equal():
    comparator = ParameterComparator()

    result = comparator.compare_hpf(
        current=100.0,
        expected=100.0,
    )

    assert result == 0.0


def test_compare_hpf_different():
    comparator = ParameterComparator()

    result = comparator.compare_hpf(
        current=120.0,
        expected=100.0,
    )

    assert result == 20.0


def test_compare_lpf_equal():
    comparator = ParameterComparator()

    result = comparator.compare_lpf(
        current=18000.0,
        expected=18000.0,
    )

    assert result == 0.0


def test_compare_lpf_different():
    comparator = ParameterComparator()

    result = comparator.compare_lpf(
        current=20000.0,
        expected=18000.0,
    )

    assert result == 2000.0


# ==========================================================
# Tolerâncias (Etapa 5C)
# ==========================================================


def test_difference_within_tolerance():
    """
    Deve considerar o valor dentro da
    tolerância.
    """

    comparator = ParameterComparator()

    assert comparator.is_within_tolerance(
        difference=0.5,
        tolerance=1.0,
    )


def test_difference_outside_tolerance():
    """
    Deve considerar o valor fora da
    tolerância.
    """

    comparator = ParameterComparator()

    assert not comparator.is_within_tolerance(
        difference=2.0,
        tolerance=1.0,
    )


def test_gain_ok():
    """
    Deve validar ganho dentro da
    tolerância.
    """

    comparator = ParameterComparator()

    assert comparator.is_gain_ok(
        current=2.5,
        expected=2.0,
    )


def test_gain_not_ok():
    """
    Deve reprovar ganho fora da
    tolerância.
    """

    comparator = ParameterComparator()

    assert not comparator.is_gain_ok(
        current=5.0,
        expected=2.0,
    )


def test_frequency_ok():
    """
    Deve validar frequência dentro da
    tolerância.
    """

    comparator = ParameterComparator()

    assert comparator.is_frequency_ok(
        current=230.0,
        expected=200.0,
    )


def test_frequency_not_ok():
    """
    Deve reprovar frequência fora da
    tolerância.
    """

    comparator = ParameterComparator()

    assert not comparator.is_frequency_ok(
        current=400.0,
        expected=200.0,
    )


def test_q_ok():
    """
    Deve validar fator Q dentro da
    tolerância.
    """

    comparator = ParameterComparator()

    assert comparator.is_q_ok(
        current=1.30,
        expected=1.20,
    )


def test_q_not_ok():
    """
    Deve reprovar fator Q fora da
    tolerância.
    """

    comparator = ParameterComparator()

    assert not comparator.is_q_ok(
        current=2.0,
        expected=1.2,
    )


def test_hpf_ok():
    """
    Deve validar HPF dentro da
    tolerância.
    """

    comparator = ParameterComparator()

    assert comparator.is_hpf_ok(
        current=105.0,
        expected=100.0,
    )


def test_hpf_not_ok():
    """
    Deve reprovar HPF fora da
    tolerância.
    """

    comparator = ParameterComparator()

    assert not comparator.is_hpf_ok(
        current=130.0,
        expected=100.0,
    )


def test_lpf_ok():
    """
    Deve validar LPF dentro da
    tolerância.
    """

    comparator = ParameterComparator()

    assert comparator.is_lpf_ok(
        current=18250.0,
        expected=18000.0,
    )


def test_lpf_not_ok():
    """
    Deve reprovar LPF fora da
    tolerância.
    """

    comparator = ParameterComparator()

    assert not comparator.is_lpf_ok(
        current=19000.0,
        expected=18000.0,
    )


