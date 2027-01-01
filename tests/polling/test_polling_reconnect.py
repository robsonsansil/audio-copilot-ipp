"""
Audio Copilot

Testes do
PollingReconnect.
"""

from time import (
    sleep,
)

from polling.polling_reconnect import (
    PollingReconnect,
)


def test_create_reconnect() -> None:
    """
    Deve criar uma
    instância válida.
    """

    reconnect = (
        PollingReconnect()
    )

    assert isinstance(
        reconnect,
        PollingReconnect,
    )


def test_default_values() -> None:
    """
    Deve iniciar com
    valores padrão.
    """

    reconnect = (
        PollingReconnect()
    )

    assert (
        reconnect.max_attempts
        == 5
    )

    assert (
        reconnect.retry_interval
        .total_seconds()
        == 2.0
    )

    assert (
        reconnect.attempts
        == 0
    )

    assert (
        reconnect.last_attempt
        is None
    )


def test_custom_values() -> None:
    """
    Deve aceitar
    configuração
    personalizada.
    """

    reconnect = (
        PollingReconnect(
            max_attempts=10,
            retry_interval=5.0,
        )
    )

    assert (
        reconnect.max_attempts
        == 10
    )

    assert (
        reconnect.retry_interval
        .total_seconds()
        == 5.0
    )


def test_can_retry_initially() -> None:
    """
    Deve permitir a
    primeira tentativa.
    """

    reconnect = (
        PollingReconnect()
    )

    assert (
        reconnect.can_retry()
        is True
    )


def test_register_attempt() -> None:
    """
    Deve registrar uma
    tentativa de
    reconexão.
    """

    reconnect = (
        PollingReconnect()
    )

    reconnect.register_attempt()

    assert (
        reconnect.attempts
        == 1
    )

    assert (
        reconnect.last_attempt
        is not None
    )


def test_cannot_retry_before_interval() -> None:
    """
    Não deve permitir
    nova tentativa
    antes do intervalo.
    """

    reconnect = (
        PollingReconnect(
            retry_interval=1.0,
        )
    )

    reconnect.register_attempt()

    assert (
        reconnect.can_retry()
        is False
    )


def test_can_retry_after_interval() -> None:
    """
    Deve permitir nova
    tentativa após o
    intervalo.
    """

    reconnect = (
        PollingReconnect(
            retry_interval=0.05,
        )
    )

    reconnect.register_attempt()

    sleep(
        0.06,
    )

    assert (
        reconnect.can_retry()
        is True
    )


def test_max_attempts() -> None:
    """
    Deve respeitar o
    limite máximo de
    tentativas.
    """

    reconnect = (
        PollingReconnect(
            max_attempts=2,
            retry_interval=0.0,
        )
    )

    reconnect.register_attempt()
    reconnect.register_attempt()

    assert (
        reconnect.can_retry()
        is False
    )


def test_remaining_time() -> None:
    """
    Deve retornar o
    tempo restante.
    """

    reconnect = (
        PollingReconnect(
            retry_interval=1.0,
        )
    )

    reconnect.register_attempt()

    remaining = (
        reconnect.remaining_time()
    )

    assert (
        0.0
        < remaining
        <= 1.0
    )


def test_remaining_time_without_attempt() -> None:
    """
    Deve retornar
    zero quando ainda
    não houver
    tentativas.
    """

    reconnect = (
        PollingReconnect()
    )

    assert (
        reconnect.remaining_time()
        == 0.0
    )


def test_remaining_time_after_interval() -> None:
    """
    Deve retornar zero
    após vencer o
    intervalo.
    """

    reconnect = (
        PollingReconnect(
            retry_interval=0.05,
        )
    )

    reconnect.register_attempt()

    sleep(
        0.06,
    )

    assert (
        reconnect.remaining_time()
        == 0.0
    )


def test_reset() -> None:
    """
    Deve restaurar o
    estado inicial.
    """

    reconnect = (
        PollingReconnect()
    )

    reconnect.register_attempt()

    reconnect.reset()

    assert (
        reconnect.attempts
        == 0
    )

    assert (
        reconnect.last_attempt
        is None
    )

    assert (
        reconnect.can_retry()
        is True
    )


