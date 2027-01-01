"""
Audio Copilot

Testes do
SnapshotComparer.
"""

from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
)

from state_synchronizer.change_type import (
    ChangeType,
)
from state_synchronizer.snapshot_comparer import (
    SnapshotComparer,
)


def test_compare_empty_snapshots() -> None:
    """
    Não deve
    encontrar
    diferenças entre
    snapshots vazios.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 0
    )

    assert (
        comparer.has_changes(
            previous,
            current,
        )
        is False
    )


def test_created_channel() -> None:
    """
    Deve detectar um
    canal criado.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    change = (
        changes.changes[0]
    )

    assert (
        change.object_type
        == "channel"
    )

    assert (
        change.object_name
        == "CH01"
    )

    assert (
        change.change_type
        == ChangeType.CREATED
    )


def test_removed_channel() -> None:
    """
    Deve detectar um
    canal removido.
    """

    previous = (
        ConsoleSnapshot()
    )

    previous.channels[
        "CH01"
    ] = object()

    current = (
        ConsoleSnapshot()
    )

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        changes.changes[
            0
        ].change_type
        == ChangeType.REMOVED
    )


def test_updated_channel() -> None:
    """
    Deve detectar um
    canal
    atualizado.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    previous.channels[
        "CH01"
    ] = "A"

    current.channels[
        "CH01"
    ] = "B"

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    change = (
        changes.changes[0]
    )

    assert (
        change.change_type
        == ChangeType.UPDATED
    )

    assert (
        change.old_value
        == "A"
    )

    assert (
        change.new_value
        == "B"
    )


def test_created_bus() -> None:
    """
    Deve detectar um
    bus criado.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.buses[
        "BUS1"
    ] = object()

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        changes.changes[
            0
        ].object_type
        == "bus"
    )


def test_created_fx() -> None:
    """
    Deve detectar um
    FX criado.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.fx[
        "FX1"
    ] = object()

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        changes.changes[
            0
        ].object_type
        == "fx"
    )


def test_created_processor() -> None:
    """
    Deve detectar um
    processador
    criado.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.processors[
        "PROC1"
    ] = object()

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        changes.changes[
            0
        ].object_type
        == "processor"
    )


def test_created_scene() -> None:
    """
    Deve detectar uma
    cena criada.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.scenes[
        "Scene"
    ] = object()

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        changes.changes[
            0
        ].object_type
        == "scene"
    )


def test_created_global() -> None:
    """
    Deve detectar um
    parâmetro global
    criado.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.globals[
        "sample_rate"
    ] = 48000

    comparer = (
        SnapshotComparer()
    )

    changes = (
        comparer.compare(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        changes.changes[
            0
        ].object_type
        == "global"
    )


def test_has_changes_true() -> None:
    """
    Deve indicar que
    existem
    alterações.
    """

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    comparer = (
        SnapshotComparer()
    )

    assert (
        comparer.has_changes(
            previous,
            current,
        )
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    comparer = (
        SnapshotComparer()
    )

    assert isinstance(
        comparer,
        SnapshotComparer,
    )


