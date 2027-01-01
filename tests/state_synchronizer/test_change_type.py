"""
Audio Copilot

Testes do
ChangeType.
"""

from state_synchronizer.change_type import (
    ChangeType,
)


def test_created() -> None:
    """
    Deve possuir o
    estado CREATED.
    """

    assert (
        ChangeType.CREATED
        == "created"
    )


def test_updated() -> None:
    """
    Deve possuir o
    estado UPDATED.
    """

    assert (
        ChangeType.UPDATED
        == "updated"
    )


def test_removed() -> None:
    """
    Deve possuir o
    estado REMOVED.
    """

    assert (
        ChangeType.REMOVED
        == "removed"
    )


def test_moved() -> None:
    """
    Deve possuir o
    estado MOVED.
    """

    assert (
        ChangeType.MOVED
        == "moved"
    )


def test_unchanged() -> None:
    """
    Deve possuir o
    estado
    UNCHANGED.
    """

    assert (
        ChangeType.UNCHANGED
        == "unchanged"
    )


def test_total_states() -> None:
    """
    Deve possuir
    cinco estados.
    """

    assert (
        len(
            ChangeType,
        )
        == 5
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    assert isinstance(
        ChangeType.CREATED,
        ChangeType,
    )


