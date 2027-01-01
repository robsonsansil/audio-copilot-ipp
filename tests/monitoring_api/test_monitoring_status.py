"""
Testes da
MonitoringStatus.
"""

from monitoring_api.monitoring_status import (
    MonitoringStatus,
)


def test_create_status() -> None:
    """
    Deve criar o
    estado padrão.
    """

    status = (
        MonitoringStatus()
    )

    assert (
        status.is_running
        is False
    )

    assert (
        status.is_connected
        is False
    )

    assert (
        status.is_synchronized
        is False
    )

    assert (
        status.is_monitoring
        is False
    )

    assert (
        status.is_ready
        is False
    )


def test_start() -> None:
    """
    Deve iniciar o
    monitoramento.
    """

    status = (
        MonitoringStatus()
    )

    status.start()

    assert (
        status.is_running
        is True
    )

    assert (
        status.is_monitoring
        is True
    )


def test_stop() -> None:
    """
    Deve parar o
    monitoramento.
    """

    status = (
        MonitoringStatus()
    )

    status.start()

    status.stop()

    assert (
        status.is_running
        is False
    )

    assert (
        status.is_monitoring
        is False
    )


def test_connect() -> None:
    """
    Deve conectar
    ao console.
    """

    status = (
        MonitoringStatus()
    )

    status.connect()

    assert (
        status.is_connected
        is True
    )

    assert (
        status.is_offline
        is False
    )


def test_disconnect() -> None:
    """
    Deve desconectar
    do console.
    """

    status = (
        MonitoringStatus()
    )

    status.connect()

    status.disconnect()

    assert (
        status.is_connected
        is False
    )

    assert (
        status.is_offline
        is True
    )


def test_synchronize() -> None:
    """
    Deve sincronizar
    o console.
    """

    status = (
        MonitoringStatus()
    )

    status.synchronize()

    assert (
        status.is_synchronized
        is True
    )


def test_desynchronize() -> None:
    """
    Deve remover a
    sincronização.
    """

    status = (
        MonitoringStatus()
    )

    status.synchronize()

    status.desynchronize()

    assert (
        status.is_synchronized
        is False
    )


def test_is_ready() -> None:
    """
    Deve indicar
    sistema pronto.
    """

    status = (
        MonitoringStatus()
    )

    status.start()

    status.connect()

    status.synchronize()

    assert (
        status.is_ready
        is True
    )


def test_not_ready() -> None:
    """
    Não deve estar
    pronto.
    """

    status = (
        MonitoringStatus()
    )

    status.start()

    assert (
        status.is_ready
        is False
    )


def test_disconnect_removes_sync() -> None:
    """
    Desconectar deve
    remover a
    sincronização.
    """

    status = (
        MonitoringStatus()
    )

    status.connect()

    status.synchronize()

    status.disconnect()

    assert (
        status.is_synchronized
        is False
    )


def test_clear() -> None:
    """
    Deve limpar o
    estado.
    """

    status = (
        MonitoringStatus()
    )

    status.start()

    status.connect()

    status.synchronize()

    status.message = (
        "Teste"
    )

    status.clear()

    assert (
        status.is_running
        is False
    )

    assert (
        status.is_connected
        is False
    )

    assert (
        status.is_synchronized
        is False
    )

    assert (
        status.is_monitoring
        is False
    )

    assert (
        status.message
        == ""
    )


def test_clone() -> None:
    """
    Deve clonar o
    estado.
    """

    status = (
        MonitoringStatus()
    )

    status.start()

    status.connect()

    status.synchronize()

    status.message = (
        "Sistema OK"
    )

    clone = (
        status.clone()
    )

    assert (
        clone
        is not status
    )

    assert (
        clone.running
        == status.running
    )

    assert (
        clone.connected
        == status.connected
    )

    assert (
        clone.synchronized
        == status.synchronized
    )

    assert (
        clone.monitoring
        == status.monitoring
    )

    assert (
        clone.message
        == status.message
    )

    assert (
        clone.updated_at
        == status.updated_at
    )


def test_clone_independent() -> None:
    """
    Clone deve ser
    independente.
    """

    status = (
        MonitoringStatus()
    )

    clone = (
        status.clone()
    )

    clone.message = (
        "Clone"
    )

    assert (
        status.message
        == ""
    )

    assert (
        clone.message
        == "Clone"
    )


def test_updated_at_exists() -> None:
    """
    Deve possuir
    timestamp.
    """

    status = (
        MonitoringStatus()
    )

    assert (
        status.updated_at
        is not None
    )


def test_default_message() -> None:
    """
    Mensagem padrão
    deve ser vazia.
    """

    status = (
        MonitoringStatus()
    )

    assert (
        status.message
        == ""
    )


