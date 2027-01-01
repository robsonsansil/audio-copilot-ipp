"""
Testes da
MonitoringMetrics.
"""

from monitoring_api.monitoring_metrics import (
    MonitoringMetrics,
)


def test_create_metrics() -> None:
    """
    Deve criar as
    métricas.
    """

    metrics = (
        MonitoringMetrics()
    )

    assert (
        metrics.total_events
        == 0
    )

    assert (
        metrics.events_per_second
        == 0.0
    )

    assert (
        metrics.average_latency_ms
        == 0.0
    )


def test_register_event() -> None:
    """
    Deve registrar
    evento.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.register_event()

    assert (
        metrics.total_events
        == 1
    )


def test_register_multiple_events() -> None:
    """
    Deve registrar
    vários eventos.
    """

    metrics = (
        MonitoringMetrics()
    )

    for _ in range(
        5
    ):
        metrics.register_event()

    assert (
        metrics.total_events
        == 5
    )


def test_register_latency() -> None:
    """
    Deve registrar
    latência.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.register_latency(
        12.5
    )

    assert (
        metrics.average_latency_ms
        == 12.5
    )


def test_register_multiple_latency() -> None:
    """
    Deve calcular a
    média das
    latências.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.register_latency(
        10
    )

    metrics.register_latency(
        20
    )

    metrics.register_latency(
        30
    )

    assert (
        metrics.average_latency_ms
        == 20
    )


def test_update_events_per_second() -> None:
    """
    Deve atualizar
    eventos por
    segundo.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.events_per_second = (
        15.8
    )

    assert (
        metrics.events_per_second
        == 15.8
    )


def test_clear() -> None:
    """
    Deve limpar as
    métricas.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.register_event()

    metrics.register_latency(
        18
    )

    metrics.events_per_second = (
        4.2
    )

    metrics.clear()

    assert (
        metrics.total_events
        == 0
    )

    assert (
        metrics.events_per_second
        == 0.0
    )

    assert (
        metrics.average_latency_ms
        == 0.0
    )


def test_clone() -> None:
    """
    Deve clonar as
    métricas.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.register_event()

    metrics.register_latency(
        15
    )

    metrics.events_per_second = (
        8.5
    )

    clone = (
        metrics.clone()
    )

    assert (
        clone
        is not metrics
    )

    assert (
        clone.total_events
        == metrics.total_events
    )

    assert (
        clone.average_latency_ms
        == metrics.average_latency_ms
    )

    assert (
        clone.events_per_second
        == metrics.events_per_second
    )


def test_clone_independent() -> None:
    """
    Clone deve ser
    independente.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.register_event()

    clone = (
        metrics.clone()
    )

    clone.register_event()

    assert (
        metrics.total_events
        == 1
    )

    assert (
        clone.total_events
        == 2
    )


def test_created_at_exists() -> None:
    """
    Deve possuir
    timestamp.
    """

    metrics = (
        MonitoringMetrics()
    )

    assert (
        metrics.created_at
        is not None
    )


def test_default_values() -> None:
    """
    Deve iniciar com
    valores padrão.
    """

    metrics = (
        MonitoringMetrics()
    )

    assert (
        metrics.total_events
        == 0
    )

    assert (
        metrics.events_per_second
        == 0.0
    )

    assert (
        metrics.average_latency_ms
        == 0.0
    )


def test_latency_after_clear() -> None:
    """
    Deve zerar a
    latência após
    limpar.
    """

    metrics = (
        MonitoringMetrics()
    )

    metrics.register_latency(
        50
    )

    metrics.clear()

    assert (
        metrics.average_latency_ms
        == 0.0
    )


def test_events_counter_after_clear() -> None:
    """
    Deve reiniciar o
    contador de
    eventos.
    """

    metrics = (
        MonitoringMetrics()
    )

    for _ in range(
        10
    ):
        metrics.register_event()

    metrics.clear()

    assert (
        metrics.total_events
        == 0
    )


def test_zero_latency_initially() -> None:
    """
    Deve iniciar sem
    latência.
    """

    metrics = (
        MonitoringMetrics()
    )

    assert (
        metrics.average_latency_ms
        == 0.0
    )


def test_zero_events_per_second_initially() -> None:
    """
    Deve iniciar sem
    eventos por
    segundo.
    """

    metrics = (
        MonitoringMetrics()
    )

    assert (
        metrics.events_per_second
        == 0.0
    )


