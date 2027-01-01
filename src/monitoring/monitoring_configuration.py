"""
Audio Copilot

Configuração do
Continuous
Monitoring.
"""

from dataclasses import (
    dataclass,
)


@dataclass(
    slots=True,
)
class MonitoringConfiguration:
    """
    Configuração do
    Continuous
    Monitoring.
    """

    interval: float = (
        0.100
    )

    heartbeat_interval: float = (
        1.000
    )

    watchdog_timeout: float = (
        5.000
    )

    auto_reconnect: bool = (
        True
    )

    enabled: bool = (
        True
    )

