"""
Audio Copilot

Configuração do
Polling Engine.
"""

from dataclasses import (
    dataclass,
)


@dataclass(
    slots=True,
)
class PollingConfiguration:
    """
    Configuração do
    Polling Engine.
    """

    interval_seconds: float = (
        0.100
    )

    timeout_seconds: float = (
        5.0
    )

    reconnect_interval_seconds: float = (
        2.0
    )

    max_reconnect_attempts: int = (
        10
    )

    max_batch_size: int = (
        50
    )

    optimizer_interval: int = (
        100
    )

    snapshot_interval: int = (
        1
    )

    heartbeat_interval: float = (
        1.0
    )

    enable_batching: bool = (
        True
    )

    enable_optimizer: bool = (
        True
    )

    enable_reconnect: bool = (
        True
    )

    enable_timeout: bool = (
        True
    )

    def validate(
        self,
    ) -> None:
        """
        Valida os
        parâmetros da
        configuração.
        """

        if (
            self.interval_seconds
            <= 0
        ):
            raise ValueError(
                "interval_seconds deve ser maior que zero."
            )

        if (
            self.timeout_seconds
            <= 0
        ):
            raise ValueError(
                "timeout_seconds deve ser maior que zero."
            )

        if (
            self.reconnect_interval_seconds
            <= 0
        ):
            raise ValueError(
                "reconnect_interval_seconds deve ser maior que zero."
            )

        if (
            self.max_reconnect_attempts
            < 0
        ):
            raise ValueError(
                "max_reconnect_attempts não pode ser negativo."
            )

        if (
            self.max_batch_size
            <= 0
        ):
            raise ValueError(
                "max_batch_size deve ser maior que zero."
            )

        if (
            self.optimizer_interval
            <= 0
        ):
            raise ValueError(
                "optimizer_interval deve ser maior que zero."
            )

        if (
            self.snapshot_interval
            <= 0
        ):
            raise ValueError(
                "snapshot_interval deve ser maior que zero."
            )

        if (
            self.heartbeat_interval
            <= 0
        ):
            raise ValueError(
                "heartbeat_interval deve ser maior que zero."
            )

