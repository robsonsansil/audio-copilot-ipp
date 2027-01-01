"""
Audio Copilot

Testes do
StateSynchronizer.
"""

from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
)

from state_synchronizer.state_synchronizer import (
    StateSynchronizer,
)
from state_synchronizer.synchronization_state import (
    SynchronizationState,
)


def test_default_state() -> None:
    """
    Deve iniciar no
    estado IDLE.
    """

    synchronizer = (
        StateSynchronizer()
    )

    assert (
        synchronizer.state
        == SynchronizationState.IDLE
    )


def test_default_components() -> None:
    """
    Deve criar todos
    os componentes
    internos.
    """

    synchronizer = (
        StateSynchronizer()
    )

    assert (
        synchronizer.comparer
        is not None
    )

    assert (
        synchronizer.model
        is not None
    )

    assert (
        synchronizer.graph
        is not None
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 0
    )


def test_synchronize_without_changes() -> None:
    """
    Não deve detectar
    alterações entre
    snapshots iguais.
    """

    synchronizer = (
        StateSynchronizer()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    changes = (
        synchronizer.synchronize(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 0
    )

    assert (
        synchronizer.has_changes()
        is False
    )

    assert (
        synchronizer.state
        == SynchronizationState.FINISHED
    )


def test_synchronize_with_changes() -> None:
    """
    Deve detectar
    alterações entre
    snapshots.
    """

    synchronizer = (
        StateSynchronizer()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    changes = (
        synchronizer.synchronize(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        synchronizer.has_changes()
        is True
    )

    assert (
        synchronizer.last_changes
        is changes
    )


def test_model_receives_changes() -> None:
    """
    Deve encaminhar as
    alterações ao
    sincronizador do
    modelo.
    """

    synchronizer = (
        StateSynchronizer()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    synchronizer.synchronize(
        previous,
        current,
    )

    assert (
        synchronizer.model
        .last_changes
        .total_changes
        == 1
    )


def test_graph_receives_changes() -> None:
    """
    Deve encaminhar as
    alterações ao
    sincronizador do
    grafo.
    """

    synchronizer = (
        StateSynchronizer()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    synchronizer.synchronize(
        previous,
        current,
    )

    assert (
        synchronizer.graph
        .last_changes
        .total_changes
        == 1
    )


def test_reset() -> None:
    """
    Deve restaurar o
    estado inicial.
    """

    synchronizer = (
        StateSynchronizer()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    synchronizer.synchronize(
        previous,
        current,
    )

    synchronizer.reset()

    assert (
        synchronizer.state
        == SynchronizationState.IDLE
    )

    assert (
        synchronizer.has_changes()
        is False
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 0
    )

    assert (
        synchronizer.model
        .last_changes
        .total_changes
        == 0
    )

    assert (
        synchronizer.graph
        .last_changes
        .total_changes
        == 0
    )


def test_multiple_synchronizations() -> None:
    """
    Deve permitir
    múltiplas
    sincronizações.
    """

    synchronizer = (
        StateSynchronizer()
    )

    first = (
        ConsoleSnapshot()
    )

    second = (
        ConsoleSnapshot()
    )

    third = (
        ConsoleSnapshot()
    )

    second.channels[
        "CH01"
    ] = object()

    third.channels[
        "CH02"
    ] = object()

    synchronizer.synchronize(
        first,
        second,
    )

    first_count = (
        synchronizer.last_changes
        .total_changes
    )

    synchronizer.synchronize(
        second,
        third,
    )

    second_count = (
        synchronizer.last_changes
        .total_changes
    )

    assert (
        first_count
        == 1
    )

    assert (
        second_count
        == 2
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    synchronizer = (
        StateSynchronizer()
    )

    assert isinstance(
        synchronizer,
        StateSynchronizer,
    )


