"""
Audio Copilot

Estados do
Continuous
Monitoring.
"""

from enum import (
    StrEnum,
)


class MonitoringState(
    StrEnum,
):
    """
    Estados possíveis
    do Continuous
    Monitoring.
    """

    STOPPED = (
        "stopped"
    )

    INITIALIZING = (
        "initializing"
    )

    RUNNING = (
        "running"
    )

    PAUSED = (
        "paused"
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

