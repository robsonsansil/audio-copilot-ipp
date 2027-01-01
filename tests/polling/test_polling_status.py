"""
Audio Copilot

Testes da
PollingStatus.
"""

from polling.polling_state import (
    PollingState,
)

from polling.polling_status import (
    PollingStatus,
)


def test_default_state() -> None:
    """
    Deve iniciar no
    estado STOPPED.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.state
        == PollingState.STOPPED
    )


def test_default_running() -> None:
    """
    Deve iniciar
    desligado.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.running
        is False
    )


def test_default_poll_count() -> None:
    """
    Deve iniciar sem
    leituras.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.poll_count
        == 0
    )


def test_default_batch_count() -> None:
    """
    Deve iniciar sem
    batches.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.batch_count
        == 0
    )


def test_default_timeout_count() -> None:
    """
    Deve iniciar sem
    timeouts.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.timeout_count
        == 0
    )


def test_default_reconnect_count() -> None:
    """
    Deve iniciar sem
    reconexões.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.reconnect_count
        == 0
    )


def test_default_last_poll() -> None:
    """
    Não deve possuir
    última leitura.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.last_poll
        is None
    )


def test_default_last_batch() -> None:
    """
    Não deve possuir
    último batch.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.last_batch
        is None
    )


def test_default_last_timeout() -> None:
    """
    Não deve possuir
    último timeout.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.last_timeout
        is None
    )


def test_default_last_reconnect() -> None:
    """
    Não deve possuir
    última
    reconexão.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.last_reconnect
        is None
    )


def test_default_started_at() -> None:
    """
    Não deve possuir
    horário de
    início.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.started_at
        is None
    )


def test_default_stopped_at() -> None:
    """
    Não deve possuir
    horário de
    parada.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.stopped_at
        is None
    )


def test_default_last_error() -> None:
    """
    Não deve possuir
    erro registrado.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.last_error
        is None
    )


def test_default_metadata() -> None:
    """
    Deve iniciar com
    metadados vazios.
    """

    status = (
        PollingStatus()
    )

    assert (
        status.metadata
        == {}
    )


def test_initialize() -> None:
    """
    Deve entrar em
    inicialização.
    """

    status = (
        PollingStatus()
    )

    status.initialize()

    assert (
        status.state
        == PollingState.STARTING
    )

    assert (
        status.running
        is False
    )


def test_start() -> None:
    """
    Deve iniciar o
    polling.
    """

    status = (
        PollingStatus()
    )

    status.start()

    assert (
        status.state
        == PollingState.RUNNING
    )

    assert (
        status.running
        is True
    )

    assert (
        status.started_at
        is not None
    )


def test_stop() -> None:
    """
    Deve finalizar o
    polling.
    """

    status = (
        PollingStatus()
    )

    status.start()
    status.stop()

    assert (
        status.state
        == PollingState.STOPPED
    )

    assert (
        status.running
        is False
    )

    assert (
        status.stopped_at
        is not None
    )


def test_pause() -> None:
    """
    Deve pausar o
    polling.
    """

    status = (
        PollingStatus()
    )

    status.pause()

    assert (
        status.state
        == PollingState.PAUSED
    )

    assert (
        status.running
        is False
    )


def test_reconnect() -> None:
    """
    Deve registrar
    uma reconexão.
    """

    status = (
        PollingStatus()
    )

    status.reconnect()

    assert (
        status.state
        == PollingState.RECONNECTING
    )

    assert (
        status.reconnect_count
        == 1
    )

    assert (
        status.last_reconnect
        is not None
    )


def test_timeout() -> None:
    """
    Deve registrar
    um timeout.
    """

    status = (
        PollingStatus()
    )

    status.timeout()

    assert (
        status.state
        == PollingState.TIMEOUT
    )

    assert (
        status.timeout_count
        == 1
    )

    assert (
        status.last_timeout
        is not None
    )


def test_fail() -> None:
    """
    Deve registrar
    erro.
    """

    status = (
        PollingStatus()
    )

    status.fail(
        "Erro",
    )

    assert (
        status.state
        == PollingState.ERROR
    )

    assert (
        status.last_error
        == "Erro"
    )


def test_register_poll() -> None:
    """
    Deve registrar
    uma leitura.
    """

    status = (
        PollingStatus()
    )

    status.register_poll()

    assert (
        status.poll_count
        == 1
    )

    assert (
        status.last_poll
        is not None
    )


def test_register_batch() -> None:
    """
    Deve registrar
    um batch.
    """

    status = (
        PollingStatus()
    )

    status.register_batch()

    assert (
        status.batch_count
        == 1
    )

    assert (
        status.last_batch
        is not None
    )


def test_reset() -> None:
    """
    Deve restaurar o
    estado inicial.
    """

    status = (
        PollingStatus()
    )

    status.start()
    status.register_poll()
    status.register_batch()
    status.timeout()
    status.reconnect()
    status.fail(
        "Erro",
    )

    status.reset()

    assert (
        status.state
        == PollingState.STOPPED
    )

    assert (
        status.running
        is False
    )

    assert (
        status.poll_count
        == 0
    )

    assert (
        status.batch_count
        == 0
    )

    assert (
        status.timeout_count
        == 0
    )

    assert (
        status.reconnect_count
        == 0
    )

    assert (
        status.last_poll
        is None
    )

    assert (
        status.last_batch
        is None
    )

    assert (
        status.last_timeout
        is None
    )

    assert (
        status.last_reconnect
        is None
    )

    assert (
        status.last_error
        is None
    )

    assert (
        status.metadata
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    status = (
        PollingStatus()
    )

    assert isinstance(
        status,
        PollingStatus,
    )


