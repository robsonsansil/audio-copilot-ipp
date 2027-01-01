"""
Testes do
MetricRecord.
"""

from __future__ import annotations

from datetime import (
    datetime,
)

from metrics_engine.metric_category import (
    MetricCategory,
)
from metrics_engine.metric_level import (
    MetricLevel,
)
from metrics_engine.metric_record import (
    MetricRecord,
)


def test_create_metric_record() -> None:
    """
    Deve criar um
    registro de
    métrica.
    """

    metric = (
        MetricRecord(
            name="CPU",
            category=MetricCategory.SYSTEM,
            value=32.5,
            unit="%",
        )
    )

    assert (
        metric.name
        == "CPU"
    )

    assert (
        metric.category
        == MetricCategory.SYSTEM
    )

    assert (
        metric.value
        == 32.5
    )

    assert (
        metric.unit
        == "%"
    )

    assert (
        metric.level
        == MetricLevel.NORMAL
    )

    assert isinstance(
        metric.timestamp,
        datetime,
    )


def test_is_normal() -> None:
    """
    Deve indicar
    nível normal.
    """

    metric = (
        MetricRecord(
            level=MetricLevel.NORMAL,
        )
    )

    assert (
        metric.is_normal()
        is True
    )


def test_is_info() -> None:
    """
    Deve indicar
    nível info.
    """

    metric = (
        MetricRecord(
            level=MetricLevel.INFO,
        )
    )

    assert (
        metric.is_info()
        is True
    )


def test_is_warning() -> None:
    """
    Deve indicar
    nível warning.
    """

    metric = (
        MetricRecord(
            level=MetricLevel.WARNING,
        )
    )

    assert (
        metric.is_warning()
        is True
    )


def test_is_critical() -> None:
    """
    Deve indicar
    nível crítico.
    """

    metric = (
        MetricRecord(
            level=MetricLevel.CRITICAL,
        )
    )

    assert (
        metric.is_critical()
        is True
    )


def test_is_emergency() -> None:
    """
    Deve indicar
    nível de
    emergência.
    """

    metric = (
        MetricRecord(
            level=MetricLevel.EMERGENCY,
        )
    )

    assert (
        metric.is_emergency()
        is True
    )


def test_is_audio() -> None:
    """
    Deve identificar
    métrica de
    áudio.
    """

    metric = (
        MetricRecord(
            category=MetricCategory.AUDIO,
        )
    )

    assert (
        metric.is_audio()
        is True
    )

    assert (
        metric.is_system()
        is False
    )


def test_is_system() -> None:
    """
    Deve identificar
    métrica de
    sistema.
    """

    metric = (
        MetricRecord(
            category=MetricCategory.SYSTEM,
        )
    )

    assert (
        metric.is_system()
        is True
    )

    assert (
        metric.is_audio()
        is False
    )


def test_update_value() -> None:
    """
    Deve atualizar
    apenas o valor.
    """

    metric = (
        MetricRecord(
            value=10.0,
        )
    )

    old_timestamp = (
        metric.timestamp
    )

    metric.update(
        75.5,
    )

    assert (
        metric.value
        == 75.5
    )

    assert (
        metric.level
        == MetricLevel.NORMAL
    )

    assert (
        metric.timestamp
        >= old_timestamp
    )


def test_update_value_and_level() -> None:
    """
    Deve atualizar
    valor e nível.
    """

    metric = (
        MetricRecord(
            value=20.0,
            level=MetricLevel.NORMAL,
        )
    )

    metric.update(
        98.0,
        MetricLevel.CRITICAL,
    )

    assert (
        metric.value
        == 98.0
    )

    assert (
        metric.level
        == MetricLevel.CRITICAL
    )


def test_description() -> None:
    """
    Deve armazenar
    descrição da
    métrica.
    """

    metric = (
        MetricRecord(
            description=(
                "Uso atual da CPU"
            ),
        )
    )

    assert (
        metric.description
        == "Uso atual da CPU"
    )


