"""
Testes da
MonitoringResponse.
"""

from monitoring_api.monitoring_response import (
    MonitoringResponse,
)


def test_create_response() -> None:
    """
    Deve criar uma
    resposta padrão.
    """

    response = (
        MonitoringResponse()
    )

    assert (
        response.success
        is True
    )

    assert (
        response.is_empty
        is True
    )


def test_has_status() -> None:
    """
    Deve possuir
    estado.
    """

    response = (
        MonitoringResponse()
    )

    response.status = (
        object()
    )

    assert (
        response.has_status
        is True
    )


def test_has_snapshot() -> None:
    """
    Deve possuir
    snapshot.
    """

    response = (
        MonitoringResponse()
    )

    response.snapshot = (
        object()
    )

    assert (
        response.has_snapshot
        is True
    )


def test_has_history() -> None:
    """
    Deve possuir
    histórico.
    """

    response = (
        MonitoringResponse()
    )

    response.history.append(
        object()
    )

    assert (
        response.has_history
        is True
    )


def test_has_metrics() -> None:
    """
    Deve possuir
    métricas.
    """

    response = (
        MonitoringResponse()
    )

    response.metrics = (
        object()
    )

    assert (
        response.has_metrics
        is True
    )


def test_has_events() -> None:
    """
    Deve possuir
    eventos.
    """

    response = (
        MonitoringResponse()
    )

    response.events.append(
        object()
    )

    assert (
        response.has_events
        is True
    )


def test_has_statistics() -> None:
    """
    Deve possuir
    estatísticas.
    """

    response = (
        MonitoringResponse()
    )

    response.statistics = (
        object()
    )

    assert (
        response.has_statistics
        is True
    )


def test_has_console_model() -> None:
    """
    Deve possuir
    Console Model.
    """

    response = (
        MonitoringResponse()
    )

    response.console_model = (
        object()
    )

    assert (
        response.has_console_model
        is True
    )


def test_has_signal_graph() -> None:
    """
    Deve possuir
    Signal Graph.
    """

    response = (
        MonitoringResponse()
    )

    response.signal_graph = (
        object()
    )

    assert (
        response.has_signal_graph
        is True
    )


def test_is_empty_false() -> None:
    """
    Não deve estar
    vazia quando
    possuir dados.
    """

    response = (
        MonitoringResponse()
    )

    response.status = (
        object()
    )

    assert (
        response.is_empty
        is False
    )


def test_clear() -> None:
    """
    Deve limpar toda
    a resposta.
    """

    response = (
        MonitoringResponse()
    )

    response.status = (
        object()
    )

    response.snapshot = (
        object()
    )

    response.history.append(
        object()
    )

    response.metrics = (
        object()
    )

    response.events.append(
        object()
    )

    response.statistics = (
        object()
    )

    response.console_model = (
        object()
    )

    response.signal_graph = (
        object()
    )

    response.message = (
        "Teste"
    )

    response.clear()

    assert (
        response.is_empty
        is True
    )

    assert (
        response.message
        == ""
    )


def test_clone() -> None:
    """
    Deve clonar a
    resposta.
    """

    response = (
        MonitoringResponse()
    )

    response.status = (
        object()
    )

    response.history.append(
        "A"
    )

    response.events.append(
        "B"
    )

    response.message = (
        "OK"
    )

    clone = (
        response.clone()
    )

    assert (
        clone
        is not response
    )

    assert (
        clone.status
        is response.status
    )

    assert (
        clone.history
        == response.history
    )

    assert (
        clone.events
        == response.events
    )

    assert (
        clone.message
        == "OK"
    )


def test_clone_independent_lists() -> None:
    """
    Clone deve
    possuir listas
    independentes.
    """

    response = (
        MonitoringResponse()
    )

    response.history.append(
        "A"
    )

    clone = (
        response.clone()
    )

    clone.history.append(
        "B"
    )

    assert (
        len(
            response.history
        )
        == 1
    )

    assert (
        len(
            clone.history
        )
        == 2
    )


def test_timestamp_created() -> None:
    """
    Deve possuir
    timestamp.
    """

    response = (
        MonitoringResponse()
    )

    assert (
        response.timestamp
        is not None
    )


def test_success_flag() -> None:
    """
    Deve permitir
    resposta com
    falha.
    """

    response = (
        MonitoringResponse(
            success=False,
        )
    )

    assert (
        response.success
        is False
    )


