"""
Audio Copilot

Testes do
SynchronizationState.
"""

from state_synchronizer.synchronization_state import (
    SynchronizationState,
)


def test_idle() -> None:
    """
    Deve possuir o
    estado IDLE.
    """

    assert (
        SynchronizationState.IDLE
        == "idle"
    )


def test_comparing() -> None:
    """
    Deve possuir o
    estado COMPARING.
    """

    assert (
        SynchronizationState.COMPARING
        == "comparing"
    )


def test_synchronizing() -> None:
    """
    Deve possuir o
    estado
    SYNCHRONIZING.
    """

    assert (
        SynchronizationState.SYNCHRONIZING
        == "synchronizing"
    )


def test_finished() -> None:
    """
    Deve possuir o
    estado FINISHED.
    """

    assert (
        SynchronizationState.FINISHED
        == "finished"
    )


def test_error() -> None:
    """
    Deve possuir o
    estado ERROR.
    """

    assert (
        SynchronizationState.ERROR
        == "error"
    )


def test_total_states() -> None:
    """
    Deve possuir
    cinco estados.
    """

    assert (
        len(
            SynchronizationState,
        )
        == 5
    )


def test_instance() -> None:
    """
    Deve ser uma
    enumeração
    válida.
    """

    assert isinstance(
        SynchronizationState.IDLE,
        SynchronizationState,
    )


