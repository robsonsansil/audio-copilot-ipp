"""
Testes do
MetricLevel.
"""

from __future__ import annotations

from metrics_engine.metric_level import (
    MetricLevel,
)


def test_enum_values() -> None:
    """
    Deve possuir os
    valores
    esperados.
    """

    assert (
        MetricLevel.NORMAL.value
        == "normal"
    )

    assert (
        MetricLevel.INFO.value
        == "info"
    )

    assert (
        MetricLevel.WARNING.value
        == "warning"
    )

    assert (
        MetricLevel.CRITICAL.value
        == "critical"
    )

    assert (
        MetricLevel.EMERGENCY.value
        == "emergency"
    )


def test_is_normal() -> None:
    """
    Deve identificar
    nível normal.
    """

    assert (
        MetricLevel.NORMAL.is_normal()
        is True
    )

    assert (
        MetricLevel.WARNING.is_normal()
        is False
    )


def test_is_info() -> None:
    """
    Deve identificar
    nível de
    informação.
    """

    assert (
        MetricLevel.INFO.is_info()
        is True
    )

    assert (
        MetricLevel.NORMAL.is_info()
        is False
    )


def test_is_warning() -> None:
    """
    Deve identificar
    nível de alerta.
    """

    assert (
        MetricLevel.WARNING.is_warning()
        is True
    )

    assert (
        MetricLevel.CRITICAL.is_warning()
        is False
    )


def test_is_critical() -> None:
    """
    Deve identificar
    nível crítico.
    """

    assert (
        MetricLevel.CRITICAL.is_critical()
        is True
    )

    assert (
        MetricLevel.WARNING.is_critical()
        is False
    )


def test_is_emergency() -> None:
    """
    Deve identificar
    nível de
    emergência.
    """

    assert (
        MetricLevel.EMERGENCY.is_emergency()
        is True
    )

    assert (
        MetricLevel.CRITICAL.is_emergency()
        is False
    )


def test_priority_values() -> None:
    """
    Deve retornar as
    prioridades
    corretas.
    """

    assert (
        MetricLevel.NORMAL.priority
        == 0
    )

    assert (
        MetricLevel.INFO.priority
        == 1
    )

    assert (
        MetricLevel.WARNING.priority
        == 2
    )

    assert (
        MetricLevel.CRITICAL.priority
        == 3
    )

    assert (
        MetricLevel.EMERGENCY.priority
        == 4
    )


def test_is_higher_than() -> None:
    """
    Deve comparar
    prioridades.
    """

    assert (
        MetricLevel.CRITICAL.is_higher_than(
            MetricLevel.WARNING,
        )
        is True
    )

    assert (
        MetricLevel.NORMAL.is_higher_than(
            MetricLevel.INFO,
        )
        is False
    )


def test_is_lower_than() -> None:
    """
    Deve comparar
    prioridades.
    """

    assert (
        MetricLevel.WARNING.is_lower_than(
            MetricLevel.CRITICAL,
        )
        is True
    )

    assert (
        MetricLevel.EMERGENCY.is_lower_than(
            MetricLevel.NORMAL,
        )
        is False
    )


def test_total_levels() -> None:
    """
    Deve possuir
    cinco níveis.
    """

    assert (
        len(
            MetricLevel,
        )
        == 5
    )


