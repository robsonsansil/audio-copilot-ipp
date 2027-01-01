"""
Audio Copilot

Testes da
PollingState.
"""

from polling.polling_state import (
    PollingState,
)


def test_stopped_value() -> None:
    """
    Deve possuir o
    valor stopped.
    """

    assert (
        PollingState.STOPPED
        == "stopped"
    )


def test_starting_value() -> None:
    """
    Deve possuir o
    valor starting.
    """

    assert (
        PollingState.STARTING
        == "starting"
    )


def test_running_value() -> None:
    """
    Deve possuir o
    valor running.
    """

    assert (
        PollingState.RUNNING
        == "running"
    )


def test_paused_value() -> None:
    """
    Deve possuir o
    valor paused.
    """

    assert (
        PollingState.PAUSED
        == "paused"
    )


def test_timeout_value() -> None:
    """
    Deve possuir o
    valor timeout.
    """

    assert (
        PollingState.TIMEOUT
        == "timeout"
    )


def test_reconnecting_value() -> None:
    """
    Deve possuir o
    valor reconnecting.
    """

    assert (
        PollingState.RECONNECTING
        == "reconnecting"
    )


def test_stopping_value() -> None:
    """
    Deve possuir o
    valor stopping.
    """

    assert (
        PollingState.STOPPING
        == "stopping"
    )


def test_error_value() -> None:
    """
    Deve possuir o
    valor error.
    """

    assert (
        PollingState.ERROR
        == "error"
    )


def test_enum_size() -> None:
    """
    Deve possuir
    exatamente oito
    estados.
    """

    assert (
        len(
            PollingState,
        )
        == 8
    )


def test_enum_type() -> None:
    """
    Deve ser uma
    enumeração
    válida.
    """

    assert isinstance(
        PollingState.RUNNING,
        PollingState,
    )


