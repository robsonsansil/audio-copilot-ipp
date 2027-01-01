"""
Audio Copilot

Testes do
MetricsSnapshot.
"""

from datetime import (
    datetime,
)

from metrics_engine.metric_level import (
    MetricLevel,
)

from metrics_engine.metrics_snapshot import (
    MetricsSnapshot,
)


def test_create_snapshot(
) -> None:
    """
    Deve criar um
    snapshot vazio.
    """

    snapshot = (
        MetricsSnapshot()
    )

    assert (
        snapshot
        is not None
    )


def test_default_sequence(
) -> None:
    """
    Deve iniciar com
    sequência zero.
    """

    snapshot = (
        MetricsSnapshot()
    )

    assert (
        snapshot.sequence
        == 0
    )


def test_default_timestamp(
) -> None:
    """
    Deve iniciar com
    timestamp.
    """

    snapshot = (
        MetricsSnapshot()
    )

    assert isinstance(
        snapshot.timestamp,
        datetime,
    )


def test_next_sequence(
) -> None:
    """
    Deve incrementar
    sequência.
    """

    snapshot = (
        MetricsSnapshot()
    )

    snapshot.next_sequence()

    assert (
        snapshot.sequence
        == 1
    )


def test_total_metrics(
) -> None:
    """
    Deve retornar o
    total correto.
    """

    snapshot = (
        MetricsSnapshot()
    )

    assert (
        snapshot.total_metrics
        == 15
    )


def test_all_metrics(
) -> None:
    """
    Deve retornar
    todas as
    métricas.
    """

    snapshot = (
        MetricsSnapshot()
    )

    assert (
        len(
            snapshot.all_metrics,
        )
        == 15
    )


def test_has_warning_false(
) -> None:
    """
    Não deve haver
    alerta.
    """

    snapshot = (
        MetricsSnapshot()
    )

    assert (
        snapshot.has_warning
        is False
    )


def test_has_warning_audio(
) -> None:
    """
    Deve detectar
    alerta de áudio.
    """

    snapshot = (
        MetricsSnapshot()
    )

    snapshot.audio.peak.level = (
        MetricLevel.WARNING
    )

    assert (
        snapshot.has_warning
        is True
    )


def test_has_warning_system(
) -> None:
    """
    Deve detectar
    alerta do
    sistema.
    """

    snapshot = (
        MetricsSnapshot()
    )

    snapshot.system.cpu.level = (
        MetricLevel.WARNING
    )

    assert (
        snapshot.has_warning
        is True
    )


def test_has_critical_audio(
) -> None:
    """
    Deve detectar
    crítico no
    áudio.
    """

    snapshot = (
        MetricsSnapshot()
    )

    snapshot.audio.clipping.level = (
        MetricLevel.CRITICAL
    )

    assert (
        snapshot.has_critical
        is True
    )


def test_has_critical_system(
) -> None:
    """
    Deve detectar
    crítico no
    sistema.
    """

    snapshot = (
        MetricsSnapshot()
    )

    snapshot.system.memory.level = (
        MetricLevel.CRITICAL
    )

    assert (
        snapshot.has_critical
        is True
    )


def test_reset_snapshot(
) -> None:
    """
    Deve limpar
    todas as
    métricas.
    """

    snapshot = (
        MetricsSnapshot()
    )

    snapshot.audio.peak.value = (
        5.0
    )

    snapshot.audio.peak.level = (
        MetricLevel.CRITICAL
    )

    snapshot.system.cpu.value = (
        90.0
    )

    snapshot.system.cpu.level = (
        MetricLevel.WARNING
    )

    snapshot.next_sequence()

    snapshot.reset()

    assert (
        snapshot.sequence
        == 0
    )

    assert (
        snapshot.audio.peak.value
        == 0.0
    )

    assert (
        snapshot.system.cpu.value
        == 0.0
    )

    assert (
        snapshot.audio.peak.level
        == MetricLevel.NORMAL
    )

    assert (
        snapshot.system.cpu.level
        == MetricLevel.NORMAL
    )


def test_timestamp_updated(
) -> None:
    """
    Deve atualizar o
    timestamp ao
    avançar sequência.
    """

    snapshot = (
        MetricsSnapshot()
    )

    old = (
        snapshot.timestamp
    )

    snapshot.next_sequence()

    assert (
        snapshot.timestamp
        >= old
    )


