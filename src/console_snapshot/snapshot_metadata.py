"""
Audio Copilot

Metadados do
Console Snapshot.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)

from console_snapshot.snapshot_state import (
    SnapshotState,
)


@dataclass(
    slots=True,
)
class SnapshotMetadata:
    """
    Metadados de um
    Console Snapshot.
    """

    state: SnapshotState = (
        SnapshotState.EMPTY
    )

    timestamp: (
        datetime | None
    ) = None

    console_model: str = (
        ""
    )

    firmware: str = (
        ""
    )

    serial: str = (
        ""
    )

    poll_number: int = (
        0
    )

    cycle_number: int = (
        0
    )

    latency_ms: float = (
        0.0
    )

    elapsed_ms: float = (
        0.0
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    def start_build(
        self,
    ) -> None:
        """
        Inicia a
        construção do
        snapshot.
        """

        self.state = (
            SnapshotState.BUILDING
        )

        self.timestamp = (
            datetime.now()
        )

    def finish_build(
        self,
    ) -> None:
        """
        Finaliza a
        construção do
        snapshot.
        """

        self.state = (
            SnapshotState.READY
        )

    def invalidate(
        self,
    ) -> None:
        """
        Marca o
        snapshot como
        inválido.
        """

        self.state = (
            SnapshotState.INVALID
        )

    def mark_stale(
        self,
    ) -> None:
        """
        Marca o
        snapshot como
        desatualizado.
        """

        self.state = (
            SnapshotState.STALE
        )

    def next_poll(
        self,
    ) -> None:
        """
        Incrementa o
        contador de
        leituras.
        """

        self.poll_number += (
            1
        )

    def next_cycle(
        self,
    ) -> None:
        """
        Incrementa o
        contador de
        ciclos.
        """

        self.cycle_number += (
            1
        )

    def reset(
        self,
    ) -> None:
        """
        Restaura os
        metadados para
        o estado inicial.
        """

        self.state = (
            SnapshotState.EMPTY
        )

        self.timestamp = (
            None
        )

        self.console_model = (
            ""
        )

        self.firmware = (
            ""
        )

        self.serial = (
            ""
        )

        self.poll_number = (
            0
        )

        self.cycle_number = (
            0
        )

        self.latency_ms = (
            0.0
        )

        self.elapsed_ms = (
            0.0
        )

        self.metadata.clear()

