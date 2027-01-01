"""
Audio Copilot

Tipos de
alterações
detectadas pelo
State
Synchronizer.
"""

from enum import (
    StrEnum,
)


class ChangeType(
    StrEnum,
):
    """
    Representa os
    tipos de
    alterações
    encontradas entre
    dois snapshots.
    """

    CREATED = (
        "created"
    )

    UPDATED = (
        "updated"
    )

    REMOVED = (
        "removed"
    )

    MOVED = (
        "moved"
    )

    UNCHANGED = (
        "unchanged"
    )

