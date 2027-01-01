"""
Audio Copilot

Testes do
AudioMetrics.
"""

from __future__ import annotations

from metrics_engine.audio_metrics import (
    AudioMetrics,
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


def test_create_audio_metrics(
) -> None:
    """
    Deve criar um
    conjunto de
    métricas.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics,
        AudioMetrics,
    )


def test_default_peak(
) -> None:
    """
    Peak deve ser um
    MetricRecord.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics.peak,
        MetricRecord,
    )

    assert (
        metrics.peak.category
        == MetricCategory.AUDIO
    )


def test_default_rms(
) -> None:
    """
    RMS deve ser um
    MetricRecord.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics.rms,
        MetricRecord,
    )


def test_default_headroom(
) -> None:
    """
    Headroom deve ser
    um MetricRecord.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics.headroom,
        MetricRecord,
    )


def test_default_clipping(
) -> None:
    """
    Clipping deve ser
    um MetricRecord.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics.clipping,
        MetricRecord,
    )


def test_default_overload(
) -> None:
    """
    Overload deve ser
    um MetricRecord.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics.overload,
        MetricRecord,
    )


def test_default_silence(
) -> None:
    """
    Silence deve ser
    um MetricRecord.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics.silence,
        MetricRecord,
    )


def test_default_signal_noise_ratio(
) -> None:
    """
    SNR deve ser um
    MetricRecord.
    """

    metrics = (
        AudioMetrics()
    )

    assert isinstance(
        metrics.signal_noise_ratio,
        MetricRecord,
    )


def test_total_metrics(
) -> None:
    """
    Deve possuir sete
    métricas.
    """

    metrics = (
        AudioMetrics()
    )

    assert (
        metrics.total_metrics
        == 7
    )


def test_all_metrics(
) -> None:
    """
    Deve retornar a
    lista completa.
    """

    metrics = (
        AudioMetrics()
    )

    assert (
        len(
            metrics.all_metrics,
        )
        == 7
    )


def test_has_warning_false(
) -> None:
    """
    Não deve haver
    alerta.
    """

    metrics = (
        AudioMetrics()
    )

    assert (
        metrics.has_warning
        is False
    )


def test_has_warning_true(
) -> None:
    """
    Deve detectar
    alerta.
    """

    metrics = (
        AudioMetrics()
    )

    metrics.peak.level = (
        MetricLevel.WARNING
    )

    assert (
        metrics.has_warning
        is True
    )


def test_has_critical_false(
) -> None:
    """
    Não deve haver
    condição crítica.
    """

    metrics = (
        AudioMetrics()
    )

    assert (
        metrics.has_critical
        is False
    )


def test_has_critical_true(
) -> None:
    """
    Deve detectar
    condição crítica.
    """

    metrics = (
        AudioMetrics()
    )

    metrics.clipping.level = (
        MetricLevel.CRITICAL
    )

    assert (
        metrics.has_critical
        is True
    )


def test_reset(
) -> None:
    """
    Deve limpar todas
    as métricas.
    """

    metrics = (
        AudioMetrics()
    )

    metrics.peak.value = (
        -1.2
    )

    metrics.peak.level = (
        MetricLevel.CRITICAL
    )

    metrics.reset()

    assert (
        metrics.peak.value
        == 0.0
    )

    assert (
        metrics.peak.level
        == MetricLevel.NORMAL
    )


