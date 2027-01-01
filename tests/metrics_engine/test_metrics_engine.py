"""
Testes do
MetricsEngine.
"""

from metrics_engine.metric_level import (
    MetricLevel,
)
from metrics_engine.metrics_engine import (
    MetricsEngine,
)
from metrics_engine.metrics_snapshot import (
    MetricsSnapshot,
)


def test_create() -> None:
    """
    Deve criar o
    mecanismo.
    """

    engine = (
        MetricsEngine()
    )

    assert isinstance(
        engine,
        MetricsEngine,
    )


def test_snapshot_exists() -> None:
    """
    Deve possuir
    snapshot.
    """

    engine = (
        MetricsEngine()
    )

    assert isinstance(
        engine.snapshot,
        MetricsSnapshot,
    )


def test_audio_reference() -> None:
    """
    Deve retornar
    áudio.
    """

    engine = (
        MetricsEngine()
    )

    assert (
        engine.audio
        is engine.snapshot.audio
    )


def test_system_reference() -> None:
    """
    Deve retornar
    sistema.
    """

    engine = (
        MetricsEngine()
    )

    assert (
        engine.system
        is engine.snapshot.system
    )


def test_sequence_default() -> None:
    """
    Sequência inicia
    em zero.
    """

    engine = (
        MetricsEngine()
    )

    assert (
        engine.snapshot.sequence
        == 0
    )


def test_update_sequence() -> None:
    """
    Deve atualizar
    sequência.
    """

    engine = (
        MetricsEngine()
    )

    engine.snapshot.sequence = (
        10
    )

    assert (
        engine.snapshot.sequence
        == 10
    )


def test_total_metrics() -> None:
    """
    Deve possuir
    quinze métricas.
    """

    engine = (
        MetricsEngine()
    )

    assert (
        engine.snapshot.total_metrics
        == 15
    )


def test_has_warning_false() -> None:
    """
    Não possui
    alerta.
    """

    engine = (
        MetricsEngine()
    )

    assert (
        engine.snapshot.has_warning
        is False
    )


def test_has_warning_audio() -> None:
    """
    Detecta alerta
    no áudio.
    """

    engine = (
        MetricsEngine()
    )

    engine.audio.peak.level = (
        MetricLevel.WARNING
    )

    assert (
        engine.snapshot.has_warning
        is True
    )


def test_has_warning_system() -> None:
    """
    Detecta alerta
    no sistema.
    """

    engine = (
        MetricsEngine()
    )

    engine.system.cpu.level = (
        MetricLevel.WARNING
    )

    assert (
        engine.snapshot.has_warning
        is True
    )


def test_has_critical_false() -> None:
    """
    Não possui
    crítico.
    """

    engine = (
        MetricsEngine()
    )

    assert (
        engine.snapshot.has_critical
        is False
    )


def test_has_critical_audio() -> None:
    """
    Detecta crítico
    no áudio.
    """

    engine = (
        MetricsEngine()
    )

    engine.audio.clipping.level = (
        MetricLevel.CRITICAL
    )

    assert (
        engine.snapshot.has_critical
        is True
    )


def test_has_critical_system() -> None:
    """
    Detecta crítico
    no sistema.
    """

    engine = (
        MetricsEngine()
    )

    engine.system.cpu.level = (
        MetricLevel.CRITICAL
    )

    assert (
        engine.snapshot.has_critical
        is True
    )


def test_reset() -> None:
    """
    Deve limpar
    todas as
    métricas.
    """

    engine = (
        MetricsEngine()
    )

    engine.audio.peak.value = (
        12.5
    )

    engine.audio.peak.level = (
        MetricLevel.CRITICAL
    )

    engine.system.cpu.value = (
        90.0
    )

    engine.system.cpu.level = (
        MetricLevel.WARNING
    )

    engine.reset()

    assert (
        engine.audio.peak.value
        == 0.0
    )

    assert (
        engine.system.cpu.value
        == 0.0
    )

    assert (
        engine.audio.peak.level
        == MetricLevel.NORMAL
    )

    assert (
        engine.system.cpu.level
        == MetricLevel.NORMAL
    )


def test_snapshot_property() -> None:
    """
    Deve retornar o
    snapshot atual.
    """

    engine = (
        MetricsEngine()
    )

    snapshot = (
        engine.snapshot
    )

    assert (
        engine.snapshot
        is snapshot
    )


