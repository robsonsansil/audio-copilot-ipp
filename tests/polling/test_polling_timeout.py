"""
Audio Copilot

Testes do
PollingTimeout.
"""

from time import (
    sleep,
)

from polling.polling_timeout import (
    PollingTimeout,
)


def test_default_timeout() -> None:
    """
    Deve utilizar o
    timeout padrão.
    """

    timeout = (
        PollingTimeout()
    )

    assert (
        timeout.timeout.total_seconds()
        == 2.0
    )


def test_custom_timeout() -> None:
    """
    Deve permitir um
    timeout
    personalizado.
    """

    timeout = (
        PollingTimeout(
            timeout_seconds=5.0,
        )
    )

    assert (
        timeout.timeout.total_seconds()
        == 5.0
    )


def test_not_running_by_default() -> None:
    """
    Não deve iniciar
    executando.
    """

    timeout = (
        PollingTimeout()
    )

    assert (
        timeout.is_running()
        is False
    )


def test_start() -> None:
    """
    Deve iniciar a
    contagem do
    timeout.
    """

    timeout = (
        PollingTimeout()
    )

    timeout.start()

    assert (
        timeout.is_running()
        is True
    )

    assert (
        timeout.started_at
        is not None
    )


def test_stop() -> None:
    """
    Deve interromper
    a contagem do
    timeout.
    """

    timeout = (
        PollingTimeout()
    )

    timeout.start()

    timeout.stop()

    assert (
        timeout.is_running()
        is False
    )

    assert (
        timeout.started_at
        is None
    )


def test_reset() -> None:
    """
    Deve reiniciar a
    contagem do
    timeout.
    """

    timeout = (
        PollingTimeout()
    )

    timeout.start()

    first = (
        timeout.started_at
    )

    sleep(
        0.01,
    )

    timeout.reset()

    assert (
        timeout.started_at
        > first
    )


def test_elapsed_time() -> None:
    """
    Deve retornar o
    tempo decorrido.
    """

    timeout = (
        PollingTimeout()
    )

    timeout.start()

    sleep(
        0.05,
    )

    assert (
        timeout.elapsed_time()
        > 0.0
    )


def test_remaining_time() -> None:
    """
    Deve retornar o
    tempo restante.
    """

    timeout = (
        PollingTimeout(
            timeout_seconds=1.0,
        )
    )

    timeout.start()

    remaining = (
        timeout.remaining_time()
    )

    assert (
        0.0
        < remaining
        <= 1.0
    )


def test_not_timed_out() -> None:
    """
    Não deve indicar
    timeout antes do
    prazo.
    """

    timeout = (
        PollingTimeout(
            timeout_seconds=1.0,
        )
    )

    timeout.start()

    assert (
        timeout.has_timed_out()
        is False
    )


def test_has_timed_out() -> None:
    """
    Deve detectar o
    timeout após o
    prazo.
    """

    timeout = (
        PollingTimeout(
            timeout_seconds=0.05,
        )
    )

    timeout.start()

    sleep(
        0.06,
    )

    assert (
        timeout.has_timed_out()
        is True
    )


def test_remaining_after_timeout() -> None:
    """
    Deve retornar
    zero após o
    timeout.
    """

    timeout = (
        PollingTimeout(
            timeout_seconds=0.05,
        )
    )

    timeout.start()

    sleep(
        0.06,
    )

    assert (
        timeout.remaining_time()
        == 0.0
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    timeout = (
        PollingTimeout()
    )

    assert isinstance(
        timeout,
        PollingTimeout,
    )


