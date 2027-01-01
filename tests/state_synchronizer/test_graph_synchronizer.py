"""
Audio Copilot

Testes do
GraphSynchronizer.
"""

from state_synchronizer.change_record import (
    ChangeRecord,
)
from state_synchronizer.change_set import (
    ChangeSet,
)
from state_synchronizer.graph_synchronizer import (
    GraphSynchronizer,
)


def test_default_values() -> None:
    """
    Deve iniciar sem
    grafo e sem
    alterações.
    """

    synchronizer = (
        GraphSynchronizer()
    )

    assert (
        synchronizer.graph
        is None
    )

    assert (
        synchronizer.has_graph()
        is False
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 0
    )


def test_attach_graph() -> None:
    """
    Deve associar um
    grafo.
    """

    synchronizer = (
        GraphSynchronizer()
    )

    graph = object()

    synchronizer.attach_graph(
        graph,
    )

    assert (
        synchronizer.graph
        is graph
    )

    assert (
        synchronizer.has_graph()
        is True
    )


def test_synchronize() -> None:
    """
    Deve registrar o
    último conjunto
    de alterações.
    """

    synchronizer = (
        GraphSynchronizer()
    )

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(),
    )

    synchronizer.synchronize(
        changes,
    )

    assert (
        synchronizer.last_changes
        is changes
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar as
    alterações.
    """

    synchronizer = (
        GraphSynchronizer()
    )

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(),
    )

    synchronizer.synchronize(
        changes,
    )

    synchronizer.clear()

    assert (
        synchronizer.last_changes
        .total_changes
        == 0
    )


def test_clear_keeps_graph() -> None:
    """
    Deve manter o
    grafo após a
    limpeza.
    """

    synchronizer = (
        GraphSynchronizer()
    )

    graph = object()

    synchronizer.attach_graph(
        graph,
    )

    synchronizer.clear()

    assert (
        synchronizer.graph
        is graph
    )

    assert (
        synchronizer.has_graph()
        is True
    )


def test_multiple_synchronizations() -> None:
    """
    Deve substituir o
    conjunto de
    alterações.
    """

    synchronizer = (
        GraphSynchronizer()
    )

    first = (
        ChangeSet()
    )

    second = (
        ChangeSet()
    )

    first.add(
        ChangeRecord(),
    )

    second.add(
        ChangeRecord(),
    )

    second.add(
        ChangeRecord(),
    )

    synchronizer.synchronize(
        first,
    )

    synchronizer.synchronize(
        second,
    )

    assert (
        synchronizer.last_changes
        is second
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 2
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    synchronizer = (
        GraphSynchronizer()
    )

    assert isinstance(
        synchronizer,
        GraphSynchronizer,
    )


