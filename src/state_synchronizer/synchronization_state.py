"""
Audio Copilot

Estados do
State
Synchronizer.
"""

from enum import (
    StrEnum,
)


class SynchronizationState(
    StrEnum,
):
    """
    Estados do
    processo de
    sincronização.
    """

    IDLE = (
        "idle"
    )

    COMPARING = (
        "comparing"
    )

    SYNCHRONIZING = (
        "synchronizing"
    )

    FINISHED = (
        "finished"
    )

    ERROR = (
        "error"
    )

