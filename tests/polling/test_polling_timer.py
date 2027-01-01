"""
Audio Copilot

Testes do
PollingTimer.
"""

from time import (
    sleep,
)

from polling.polling_timer import (
    PollingTimer,
)


def test_default_interval() -> None:
    """
    Deve utilizar o
    intervalo padrão.
    """

    timer = (
        PollingTimer()
    )

    assert (
        timer.interval.total_seconds()
        == 0.1
    )


def test_custom_interval() -> None:
    """
    Deve permitir
    intervalo
    personalizado.
    """

    timer = (
        PollingTimer(
            interval_seconds=1.5,
        )
    )

    assert (
        timer.interval.total_seconds()
        == 1.5
    )


def test_last_execution_default() -> None:
    """
    Não deve possuir
    última execução.
    """

    timer = (
        PollingTimer()
    )

    assert (
        timer.last_execution
        is None
    )


def test_ready_when_never_executed() -> None:
    """
    Deve estar pronto
    antes da primeira
    execução.
    """

    timer = (
        PollingTimer()
    )

    assert (
        timer.is_ready()
        is True
    )


def test_mark_execution() -> None:
    """
    Deve registrar a
    última execução.
    """

    timer = (
        PollingTimer()
    )

    timer.mark_execution()

    assert (
        timer.last_execution
        is not None
    )


def test_not_ready_after_execution() -> None:
    """
    Não deve estar
    pronto logo após
    executar.
    """

    timer = (
        PollingTimer(
            interval_seconds=1.0,
        )
    )

    timer.mark_execution()

    assert (
        timer.is_ready()
        is False
    )


def test_ready_after_interval() -> None:
    """
    Deve ficar pronto
    após transcorrer
    o intervalo.
    """

    timer = (
        PollingTimer(
            interval_seconds=0.05,
        )
    )

    timer.mark_execution()

    sleep(
        0.06,
    )

    assert (
        timer.is_ready()
        is True
    )


def test_remaining_time() -> None:
    """
    Deve retornar um
    tempo restante
    válido.
    """

    timer = (
        PollingTimer(
            interval_seconds=1.0,
        )
    )

    timer.mark_execution()

    remaining = (
        timer.remaining_time()
    )

    assert (
        0.0
        < remaining
        <= 1.0
    )


def test_remaining_time_when_ready() -> None:
    """
    Deve retornar
    zero quando o
    timer estiver
    disponível.
    """

    timer = (
        PollingTimer(
            interval_seconds=0.05,
        )
    )

    timer.mark_execution()

    sleep(
        0.06,
    )

    assert (
        timer.remaining_time()
        == 0.0
    )


def test_reset() -> None:
    """
    Deve limpar a
    última execução.
    """

    timer = (
        PollingTimer()
    )

    timer.mark_execution()

    timer.reset()

    assert (
        timer.last_execution
        is None
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    timer = (
        PollingTimer()
    )

    assert isinstance(
        timer,
        PollingTimer,
    )


