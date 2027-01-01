"""
Testes da
MonitoringAPI.
"""

from monitoring_api.monitoring_api import (
    MonitoringAPI,
)
from monitoring_api.monitoring_metrics import (
    MonitoringMetrics,
)
from monitoring_api.monitoring_query import (
    MonitoringQuery,
)
from monitoring_api.monitoring_snapshot import (
    MonitoringSnapshot,
)
from monitoring_api.monitoring_status import (
    MonitoringStatus,
)


def test_create_api() -> None:
    """
    Deve criar a
    API.
    """

    api = (
        MonitoringAPI()
    )

    assert (
        api.status
        is not None
    )

    assert (
        api.snapshot
        is not None
    )

    assert (
        api.history
        is not None
    )

    assert (
        api.metrics
        is not None
    )

    assert (
        api.events
        is not None
    )

    assert (
        api.statistics
        is not None
    )


def test_execute_query() -> None:
    """
    Deve executar
    uma consulta.
    """

    api = (
        MonitoringAPI()
    )

    response = (
        api.execute(
            MonitoringQuery()
        )
    )

    assert (
        response.success
        is True
    )

    assert (
        response.status
        is not None
    )

    assert (
        response.snapshot
        is not None
    )

    assert (
        response.metrics
        is not None
    )

    assert (
        response.statistics
        is not None
    )

    assert (
        response.message
        == "Consulta realizada."
    )


def test_statistics_after_query() -> None:
    """
    Deve atualizar
    as estatísticas.
    """

    api = (
        MonitoringAPI()
    )

    api.execute(
        MonitoringQuery()
    )

    assert (
        api.statistics.total_queries
        == 1
    )

    assert (
        api.statistics.successful_queries
        == 1
    )


def test_add_event() -> None:
    """
    Deve adicionar
    evento.
    """

    api = (
        MonitoringAPI()
    )

    api.add_event(
        "Evento"
    )

    assert (
        api.total_events
        == 1
    )

    assert (
        api.statistics.total_events
        == 1
    )


def test_add_history() -> None:
    """
    Deve adicionar
    histórico.
    """

    api = (
        MonitoringAPI()
    )

    api.add_history(
        "Registro"
    )

    assert (
        api.total_history
        == 1
    )

    assert (
        api.statistics.total_history_records
        == 1
    )


def test_update_snapshot() -> None:
    """
    Deve atualizar
    snapshot.
    """

    api = (
        MonitoringAPI()
    )

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.id = (
        "S-001"
    )

    api.update_snapshot(
        snapshot
    )

    assert (
        api.snapshot.id
        == "S-001"
    )

    assert (
        api.statistics.total_snapshots
        == 1
    )


def test_update_metrics() -> None:
    """
    Deve atualizar
    métricas.
    """

    api = (
        MonitoringAPI()
    )

    metrics = (
        MonitoringMetrics()
    )

    metrics.total_events = (
        50
    )

    api.update_metrics(
        metrics
    )

    assert (
        api.metrics.total_events
        == 50
    )

    assert (
        api.statistics.total_metrics_updates
        == 1
    )


def test_update_status() -> None:
    """
    Deve atualizar
    estado.
    """

    api = (
        MonitoringAPI()
    )

    status = (
        MonitoringStatus()
    )

    status.start()

    api.update_status(
        status
    )

    assert (
        api.status.is_running
        is True
    )

    assert (
        api.statistics.total_status_requests
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar toda
    a API.
    """

    api = (
        MonitoringAPI()
    )

    api.add_event(
        "Evento"
    )

    api.add_history(
        "Registro"
    )

    api.clear()

    assert (
        api.total_events
        == 0
    )

    assert (
        api.total_history
        == 0
    )

    assert (
        api.statistics.total_queries
        == 0
    )


def test_total_events_property() -> None:
    """
    Deve retornar
    total de
    eventos.
    """

    api = (
        MonitoringAPI()
    )

    api.add_event(
        "A"
    )

    api.add_event(
        "B"
    )

    assert (
        api.total_events
        == 2
    )


def test_total_history_property() -> None:
    """
    Deve retornar
    total do
    histórico.
    """

    api = (
        MonitoringAPI()
    )

    api.add_history(
        "A"
    )

    api.add_history(
        "B"
    )

    api.add_history(
        "C"
    )

    assert (
        api.total_history
        == 3
    )


def test_execute_returns_clones() -> None:
    """
    Resposta deve
    conter cópias dos
    objetos.
    """

    api = (
        MonitoringAPI()
    )

    response = (
        api.execute(
            MonitoringQuery()
        )
    )

    assert (
        response.status
        is not api.status
    )

    assert (
        response.snapshot
        is not api.snapshot
    )

    assert (
        response.metrics
        is not api.metrics
    )

    assert (
        response.statistics
        is not api.statistics
    )


def test_update_snapshot_is_independent() -> None:
    """
    Snapshot deve
    ser copiado.
    """

    api = (
        MonitoringAPI()
    )

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.id = (
        "A"
    )

    api.update_snapshot(
        snapshot
    )

    snapshot.id = (
        "B"
    )

    assert (
        api.snapshot.id
        == "A"
    )


def test_update_metrics_is_independent() -> None:
    """
    Métricas devem
    ser copiadas.
    """

    api = (
        MonitoringAPI()
    )

    metrics = (
        MonitoringMetrics()
    )

    metrics.total_events = (
        10
    )

    api.update_metrics(
        metrics
    )

    metrics.total_events = (
        999
    )

    assert (
        api.metrics.total_events
        == 10
    )


def test_update_status_is_independent() -> None:
    """
    Estado deve ser
    copiado.
    """

    api = (
        MonitoringAPI()
    )

    status = (
        MonitoringStatus()
    )

    status.start()

    api.update_status(
        status
    )

    status.stop()

    assert (
        api.status.is_running
        is True
    )


