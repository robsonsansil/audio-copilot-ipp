"""
Audio Copilot

Testes do
ChangeSet.
"""

from state_synchronizer.change_record import (
    ChangeRecord,
)
from state_synchronizer.change_set import (
    ChangeSet,
)
from state_synchronizer.change_type import (
    ChangeType,
)


def test_default_values() -> None:
    """
    Deve iniciar sem
    alterações.
    """

    changes = (
        ChangeSet()
    )

    assert (
        changes.changes
        == []
    )

    assert (
        changes.total_changes
        == 0
    )

    assert (
        changes.has_changes
        is False
    )


def test_add() -> None:
    """
    Deve adicionar
    uma alteração.
    """

    changes = (
        ChangeSet()
    )

    record = (
        ChangeRecord()
    )

    changes.add(
        record,
    )

    assert (
        changes.total_changes
        == 1
    )

    assert (
        changes.has_changes
        is True
    )

    assert (
        changes.changes[0]
        is record
    )


def test_extend() -> None:
    """
    Deve adicionar
    várias
    alterações.
    """

    changes = (
        ChangeSet()
    )

    records = [
        ChangeRecord(),
        ChangeRecord(),
        ChangeRecord(),
    ]

    changes.extend(
        records,
    )

    assert (
        changes.total_changes
        == 3
    )


def test_clear() -> None:
    """
    Deve remover
    todas as
    alterações.
    """

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(),
    )

    changes.add(
        ChangeRecord(),
    )

    changes.clear()

    assert (
        changes.total_changes
        == 0
    )

    assert (
        changes.has_changes
        is False
    )

    assert (
        changes.changes
        == []
    )


def test_len() -> None:
    """
    Deve retornar a
    quantidade de
    alterações.
    """

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(),
    )

    changes.add(
        ChangeRecord(),
    )

    assert (
        len(
            changes,
        )
        == 2
    )


def test_iter() -> None:
    """
    Deve permitir
    iterar sobre as
    alterações.
    """

    changes = (
        ChangeSet()
    )

    first = (
        ChangeRecord()
    )

    second = (
        ChangeRecord()
    )

    changes.add(
        first,
    )

    changes.add(
        second,
    )

    result = list(
        changes,
    )

    assert (
        result[0]
        is first
    )

    assert (
        result[1]
        is second
    )


def test_bool_false() -> None:
    """
    Deve retornar
    False quando não
    houver mudanças.
    """

    changes = (
        ChangeSet()
    )

    assert (
        bool(
            changes,
        )
        is False
    )


def test_bool_true() -> None:
    """
    Deve retornar
    True quando
    houver mudanças.
    """

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(),
    )

    assert (
        bool(
            changes,
        )
        is True
    )


def test_multiple_change_types() -> None:
    """
    Deve aceitar
    diferentes tipos
    de alteração.
    """

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(
            change_type=(
                ChangeType.CREATED
            ),
        ),
    )

    changes.add(
        ChangeRecord(
            change_type=(
                ChangeType.UPDATED
            ),
        ),
    )

    changes.add(
        ChangeRecord(
            change_type=(
                ChangeType.REMOVED
            ),
        ),
    )

    assert (
        changes.total_changes
        == 3
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    changes = (
        ChangeSet()
    )

    assert isinstance(
        changes,
        ChangeSet,
    )


