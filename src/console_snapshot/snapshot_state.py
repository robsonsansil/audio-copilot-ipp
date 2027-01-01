"""
Audio Copilot

Estados do
Console Snapshot.
"""

from __future__ import annotations

from enum import (
    Enum,
)


class SnapshotState(
    str,
    Enum,
):
    """
    Estados possíveis
    de um Console
    Snapshot.
    """

    EMPTY = (
        "empty"
    )

    BUILDING = (
        "building"
    )

    READY = (
        "ready"
    )

    STALE = (
        "stale"
    )

    INVALID = (
        "invalid"
    )

