"""
Audio Copilot

Testes do
MetricsCalculator.
"""

from metrics_engine.metric_level import (
    MetricLevel,
)

from metrics_engine.metrics_calculator import (
    MetricsCalculator,
)


def test_create_snapshot(
) -> None:
    """
    Deve criar um
    snapshot.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    assert (
        snapshot
        is not None
    )


def test_update_peak(
) -> None:
    """
    Deve atualizar
    Peak.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_audio(
        snapshot.audio,
        peak=-6.0,
    )

    assert (
        snapshot.audio.peak.value
        == -6.0
    )

    assert (
        snapshot.audio.peak.level
        == MetricLevel.NORMAL
    )


def test_peak_warning(
) -> None:
    """
    Peak elevado deve
    gerar alerta.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_audio(
        snapshot.audio,
        peak=-2.0,
    )

    assert (
        snapshot.audio.peak.level
        == MetricLevel.WARNING
    )


def test_peak_critical(
) -> None:
    """
    Peak crítico.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_audio(
        snapshot.audio,
        peak=0.5,
    )

    assert (
        snapshot.audio.peak.level
        == MetricLevel.CRITICAL
    )


def test_update_cpu(
) -> None:
    """
    Deve atualizar
    CPU.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        cpu=45.0,
    )

    assert (
        snapshot.system.cpu.value
        == 45.0
    )

    assert (
        snapshot.system.cpu.level
        == MetricLevel.NORMAL
    )


def test_cpu_warning(
) -> None:
    """
    CPU em alerta.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        cpu=85.0,
    )

    assert (
        snapshot.system.cpu.level
        == MetricLevel.WARNING
    )


def test_cpu_critical(
) -> None:
    """
    CPU crítica.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        cpu=98.0,
    )

    assert (
        snapshot.system.cpu.level
        == MetricLevel.CRITICAL
    )


def test_memory_warning(
) -> None:
    """
    Memória em
    alerta.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        memory=82.0,
    )

    assert (
        snapshot.system.memory.level
        == MetricLevel.WARNING
    )


def test_memory_critical(
) -> None:
    """
    Memória crítica.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        memory=97.0,
    )

    assert (
        snapshot.system.memory.level
        == MetricLevel.CRITICAL
    )


def test_latency_warning(
) -> None:
    """
    Latência em
    alerta.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        latency=70.0,
    )

    assert (
        snapshot.system.latency.level
        == MetricLevel.WARNING
    )


def test_latency_critical(
) -> None:
    """
    Latência crítica.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        latency=120.0,
    )

    assert (
        snapshot.system.latency.level
        == MetricLevel.CRITICAL
    )


def test_clipping(
) -> None:
    """
    Clipping deve
    gerar crítico.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_audio(
        snapshot.audio,
        clipping=True,
    )

    assert (
        snapshot.audio.clipping.value
        is True
    )

    assert (
        snapshot.audio.clipping.level
        == MetricLevel.CRITICAL
    )


def test_overload(
) -> None:
    """
    Overload deve
    gerar crítico.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_audio(
        snapshot.audio,
        overload=True,
    )

    assert (
        snapshot.audio.overload.level
        == MetricLevel.CRITICAL
    )


def test_silence(
) -> None:
    """
    Silêncio deve
    gerar alerta.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_audio(
        snapshot.audio,
        silence=True,
    )

    assert (
        snapshot.audio.silence.level
        == MetricLevel.WARNING
    )


def test_communication_loss(
) -> None:
    """
    Perda de
    comunicação é
    crítica.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_system(
        snapshot.system,
        communication_loss=True,
    )

    assert (
        snapshot.system.communication_loss.value
        is True
    )

    assert (
        snapshot.system.communication_loss.level
        == MetricLevel.CRITICAL
    )


def test_update_multiple_metrics(
) -> None:
    """
    Deve atualizar
    várias métricas.
    """

    calculator = (
        MetricsCalculator()
    )

    snapshot = (
        calculator.create_snapshot()
    )

    calculator.update_audio(
        snapshot.audio,
        peak=-8.0,
        rms=-18.0,
        headroom=12.0,
    )

    calculator.update_system(
        snapshot.system,
        cpu=40.0,
        memory=55.0,
        latency=15.0,
    )

    assert (
        snapshot.audio.peak.value
        == -8.0
    )

    assert (
        snapshot.audio.rms.value
        == -18.0
    )

    assert (
        snapshot.audio.headroom.value
        == 12.0
    )

    assert (
        snapshot.system.cpu.value
        == 40.0
    )

    assert (
        snapshot.system.memory.value
        == 55.0
    )

    assert (
        snapshot.system.latency.value
        == 15.0
    )


