"""
Audio Copilot

Official Driver Plugin
Midas

Latency monitor tests.
"""

from src.official_drivers.midas.health.latency_monitor import (
    MidasLatencyMonitor,
)


def create_monitor() -> MidasLatencyMonitor:
    """
    Cria um monitor de latência para testes.
    """

    return MidasLatencyMonitor()


def test_update_first_sample() -> None:
    """
    Deve registrar a primeira amostra de latência.
    """

    monitor = create_monitor()

    monitor.update(
        12.5,
    )

    assert monitor.latency_ms == 12.5
    assert monitor.minimum_latency == 12.5
    assert monitor.maximum_latency == 12.5
    assert monitor.sample_count == 1


def test_update_multiple_samples() -> None:
    """
    Deve atualizar as estatísticas com múltiplas amostras.
    """

    monitor = create_monitor()

    monitor.update(20.0)
    monitor.update(10.0)
    monitor.update(30.0)

    assert monitor.latency_ms == 30.0
    assert monitor.minimum_latency == 10.0
    assert monitor.maximum_latency == 30.0
    assert monitor.sample_count == 3


def test_reset() -> None:
    """
    Deve reiniciar as estatísticas do monitor.
    """

    monitor = create_monitor()

    monitor.update(15.0)

    monitor.reset()

    assert monitor.latency_ms == 0.0
    assert monitor.minimum_latency == 0.0
    assert monitor.maximum_latency == 0.0
    assert monitor.sample_count == 0


def test_has_samples() -> None:
    """
    Deve indicar quando existem amostras registradas.
    """

    monitor = create_monitor()

    monitor.update(8.0)

    assert monitor.has_samples() is True


def test_has_no_samples() -> None:
    """
    Deve indicar quando não existem amostras.
    """

    monitor = create_monitor()

    assert monitor.has_samples() is False


def test_average_latency() -> None:
    """
    Deve retornar a latência média.
    """

    monitor = create_monitor()

    monitor.update(18.5)

    assert monitor.average_latency() == 18.5


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    monitor = create_monitor()

    monitor.update(12.5)

    representation = repr(monitor)

    assert "MidasLatencyMonitor" in representation
    assert "latency_ms=12.5" in representation
    assert "samples=1" in representation
