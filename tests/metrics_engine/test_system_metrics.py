"""
Testes do módulo
SystemMetrics.
"""

from metrics_engine.metric_level import (
    MetricLevel,
)
from metrics_engine.system_metrics import (
    SystemMetrics,
)


def test_create() -> None:
    """
    Deve criar o
    objeto.
    """

    metrics = (
        SystemMetrics()
    )

    assert isinstance(
        metrics,
        SystemMetrics,
    )


def test_cpu_default() -> None:
    """
    CPU inicia em
    zero.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.cpu.value
        == 0.0
    )


def test_memory_default() -> None:
    """
    Memória inicia
    em zero.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.memory.value
        == 0.0
    )


def test_latency_default() -> None:
    """
    Latência inicia
    em zero.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.latency.value
        == 0.0
    )


def test_read_time_default() -> None:
    """
    Tempo de leitura
    inicia em zero.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.read_time.value
        == 0.0
    )


def test_sync_time_default() -> None:
    """
    Tempo de
    sincronização.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.sync_time.value
        == 0.0
    )


def test_update_rate_default() -> None:
    """
    Taxa de
    atualização.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.update_rate.value
        == 0.0
    )


def test_connected_devices_default() -> None:
    """
    Dispositivos
    conectados.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.connected_devices.value
        == 0.0
    )


def test_comm_loss_default() -> None:
    """
    Comunicação.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.communication_loss.value
        is False
    )


def test_has_warning_false() -> None:
    """
    Não possui
    alerta.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.has_warning
        is False
    )


def test_has_warning_true() -> None:
    """
    Detecta alerta.
    """

    metrics = (
        SystemMetrics()
    )

    metrics.cpu.level = (
        MetricLevel.WARNING
    )

    assert (
        metrics.has_warning
        is True
    )


def test_has_critical_false() -> None:
    """
    Não possui
    crítico.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.has_critical
        is False
    )


def test_has_critical_true() -> None:
    """
    Detecta crítico.
    """

    metrics = (
        SystemMetrics()
    )

    metrics.memory.level = (
        MetricLevel.CRITICAL
    )

    assert (
        metrics.has_critical
        is True
    )


def test_total_metrics() -> None:
    """
    Total de
    métricas.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        metrics.total_metrics
        == 8
    )


def test_all_metrics() -> None:
    """
    Lista completa
    de métricas.
    """

    metrics = (
        SystemMetrics()
    )

    assert (
        len(
            metrics.all_metrics
        )
        == 8
    )


def test_reset() -> None:
    """
    Deve limpar
    todas as
    métricas.
    """

    metrics = (
        SystemMetrics()
    )

    metrics.cpu.value = (
        95.0
    )

    metrics.cpu.level = (
        MetricLevel.CRITICAL
    )

    metrics.communication_loss.value = (
        True
    )

    metrics.reset()

    assert (
        metrics.cpu.value
        == 0.0
    )

    assert (
        metrics.cpu.level
        == MetricLevel.NORMAL
    )

    assert (
        metrics.communication_loss.value
        is False
    )


