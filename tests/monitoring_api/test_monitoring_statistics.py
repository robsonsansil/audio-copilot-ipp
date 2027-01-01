"""
Testes da
MonitoringStatistics.
"""

from monitoring_api.monitoring_statistics import (
    MonitoringStatistics,
)


def test_create_statistics() -> None:
    """
    Deve criar as
    estatísticas.
    """

    statistics = (
        MonitoringStatistics()
    )

    assert (
        statistics.total_queries
        == 0
    )

    assert (
        statistics.successful_queries
        == 0
    )

    assert (
        statistics.failed_queries
        == 0
    )


def test_register_success() -> None:
    """
    Deve registrar
    sucesso.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_success()

    assert (
        statistics.total_queries
        == 1
    )

    assert (
        statistics.successful_queries
        == 1
    )

    assert (
        statistics.failed_queries
        == 0
    )


def test_register_failure() -> None:
    """
    Deve registrar
    falha.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_failure()

    assert (
        statistics.total_queries
        == 1
    )

    assert (
        statistics.failed_queries
        == 1
    )

    assert (
        statistics.successful_queries
        == 0
    )


def test_register_event() -> None:
    """
    Deve registrar
    evento.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_event()

    assert (
        statistics.total_events
        == 1
    )


def test_register_history() -> None:
    """
    Deve registrar
    histórico.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_history()

    assert (
        statistics.total_history_records
        == 1
    )


def test_success_rate() -> None:
    """
    Deve calcular a
    taxa de sucesso.
    """

    statistics = (
        MonitoringStatistics()
    )

    for _ in range(
        8
    ):
        statistics.register_success()

    for _ in range(
        2
    ):
        statistics.register_failure()

    assert (
        statistics.success_rate
        == 80.0
    )


def test_failure_rate() -> None:
    """
    Deve calcular a
    taxa de falhas.
    """

    statistics = (
        MonitoringStatistics()
    )

    for _ in range(
        8
    ):
        statistics.register_success()

    for _ in range(
        2
    ):
        statistics.register_failure()

    assert (
        statistics.failure_rate
        == 20.0
    )


def test_has_queries() -> None:
    """
    Deve indicar que
    existem
    consultas.
    """

    statistics = (
        MonitoringStatistics()
    )

    assert (
        statistics.has_queries
        is False
    )

    statistics.register_success()

    assert (
        statistics.has_queries
        is True
    )


def test_register_snapshot() -> None:
    """
    Deve registrar
    snapshot.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_snapshot()

    assert (
        statistics.total_snapshots
        == 1
    )


def test_register_metrics_update() -> None:
    """
    Deve registrar
    atualização de
    métricas.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_metrics_update()

    assert (
        statistics.total_metrics_updates
        == 1
    )


def test_register_status_request() -> None:
    """
    Deve registrar
    consulta de
    status.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_status_request()

    assert (
        statistics.total_status_requests
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar as
    estatísticas.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_success()

    statistics.register_failure()

    statistics.register_event()

    statistics.register_history()

    statistics.register_snapshot()

    statistics.register_metrics_update()

    statistics.register_status_request()

    statistics.clear()

    assert (
        statistics.total_queries
        == 0
    )

    assert (
        statistics.successful_queries
        == 0
    )

    assert (
        statistics.failed_queries
        == 0
    )

    assert (
        statistics.total_events
        == 0
    )

    assert (
        statistics.total_history_records
        == 0
    )

    assert (
        statistics.total_snapshots
        == 0
    )

    assert (
        statistics.total_metrics_updates
        == 0
    )

    assert (
        statistics.total_status_requests
        == 0
    )


def test_clone() -> None:
    """
    Deve clonar as
    estatísticas.
    """

    statistics = (
        MonitoringStatistics()
    )

    statistics.register_success()

    statistics.register_event()

    clone = (
        statistics.clone()
    )

    assert (
        clone
        is not statistics
    )

    assert (
        clone.total_queries
        == statistics.total_queries
    )

    assert (
        clone.successful_queries
        == statistics.successful_queries
    )

    assert (
        clone.total_events
        == statistics.total_events
    )


def test_clone_independent() -> None:
    """
    Clone deve ser
    independente.
    """

    statistics = (
        MonitoringStatistics()
    )

    clone = (
        statistics.clone()
    )

    clone.register_success()

    assert (
        statistics.total_queries
        == 0
    )

    assert (
        clone.total_queries
        == 1
    )


def test_created_at_exists() -> None:
    """
    Deve possuir
    timestamp.
    """

    statistics = (
        MonitoringStatistics()
    )

    assert (
        statistics.created_at
        is not None
    )


