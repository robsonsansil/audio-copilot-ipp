"""
Audio Copilot

Estados possíveis do
Polling Engine.
"""

from enum import (
    StrEnum,
)


class PollingState(
    StrEnum,
):
    """
    Estados possíveis do
    Polling Engine.
    """

    STOPPED = (
        "stopped"
    )

    STARTING = (
        "starting"
    )

    RUNNING = (
        "running"
    )

    PAUSED = (
        "paused"
    )

    TIMEOUT = (
        "timeout"
    )

    RECONNECTING = (
        "reconnecting"
    )

    STOPPING = (
        "stopping"
    )

    ERROR = (
        "error"
    )

