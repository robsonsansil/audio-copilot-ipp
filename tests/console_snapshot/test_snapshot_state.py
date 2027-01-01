"""
Audio Copilot

Testes do
SnapshotState.
"""

from console_snapshot.snapshot_state import (
    SnapshotState,
)


def test_empty_value() -> None:
    """
    Deve possuir o
    valor EMPTY.
    """

    assert (
        SnapshotState.EMPTY.value
        == "empty"
    )


def test_building_value() -> None:
    """
    Deve possuir o
    valor BUILDING.
    """

    assert (
        SnapshotState.BUILDING.value
        == "building"
    )


def test_ready_value() -> None:
    """
    Deve possuir o
    valor READY.
    """

    assert (
        SnapshotState.READY.value
        == "ready"
    )


def test_stale_value() -> None:
    """
    Deve possuir o
    valor STALE.
    """

    assert (
        SnapshotState.STALE.value
        == "stale"
    )


def test_invalid_value() -> None:
    """
    Deve possuir o
    valor INVALID.
    """

    assert (
        SnapshotState.INVALID.value
        == "invalid"
    )


def test_empty_is_enum() -> None:
    """
    EMPTY deve ser
    um SnapshotState.
    """

    assert isinstance(
        SnapshotState.EMPTY,
        SnapshotState,
    )


def test_building_is_enum() -> None:
    """
    BUILDING deve ser
    um SnapshotState.
    """

    assert isinstance(
        SnapshotState.BUILDING,
        SnapshotState,
    )


def test_ready_is_enum() -> None:
    """
    READY deve ser
    um SnapshotState.
    """

    assert isinstance(
        SnapshotState.READY,
        SnapshotState,
    )


def test_stale_is_enum() -> None:
    """
    STALE deve ser
    um SnapshotState.
    """

    assert isinstance(
        SnapshotState.STALE,
        SnapshotState,
    )


def test_invalid_is_enum() -> None:
    """
    INVALID deve ser
    um SnapshotState.
    """

    assert isinstance(
        SnapshotState.INVALID,
        SnapshotState,
    )


def test_total_states() -> None:
    """
    Deve possuir
    cinco estados.
    """

    assert (
        len(
            SnapshotState,
        )
        == 5
    )


