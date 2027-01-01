"""
Audio Copilot

Snapshot completo
do console.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from console_snapshot.bus_snapshot import (
    BusSnapshot,
)
from console_snapshot.channel_snapshot import (
    ChannelSnapshot,
)
from console_snapshot.fx_snapshot import (
    FxSnapshot,
)
from console_snapshot.processor_snapshot import (
    ProcessorSnapshot,
)
from console_snapshot.routing_snapshot import (
    RoutingSnapshot,
)
from console_snapshot.scene_snapshot import (
    SceneSnapshot,
)
from console_snapshot.snapshot_metadata import (
    SnapshotMetadata,
)
from console_snapshot.snapshot_state import (
    SnapshotState,
)


@dataclass(
    slots=True,
)
class ConsoleSnapshot:
    """
    Representa um
    snapshot completo
    do console em um
    determinado
    instante.
    """

    state: SnapshotState = (
        SnapshotState.EMPTY
    )

    metadata: SnapshotMetadata = field(
        default_factory=SnapshotMetadata,
    )

    channels: dict[
        str,
        ChannelSnapshot,
    ] = field(
        default_factory=dict,
    )

    buses: dict[
        str,
        BusSnapshot,
    ] = field(
        default_factory=dict,
    )

    fx: dict[
        str,
        FxSnapshot,
    ] = field(
        default_factory=dict,
    )

    processors: dict[
        str,
        ProcessorSnapshot,
    ] = field(
        default_factory=dict,
    )

    routing: RoutingSnapshot = field(
        default_factory=RoutingSnapshot,
    )

    scenes: dict[
        str,
        SceneSnapshot,
    ] = field(
        default_factory=dict,
    )

    globals: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    metadata_extra: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    def clear(
        self,
    ) -> None:
        """
        Limpa todo o
        snapshot.
        """

        self.state = (
            SnapshotState.EMPTY
        )

        self.metadata.reset()

        self.channels.clear()

        self.buses.clear()

        self.fx.clear()

        self.processors.clear()

        self.routing.reset()

        self.scenes.clear()

        self.globals.clear()

        self.metadata_extra.clear()

    @property
    def channel_count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        canais.
        """

        return len(
            self.channels
        )

    @property
    def bus_count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        buses.
        """

        return len(
            self.buses
        )

    @property
    def fx_count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        FX.
        """

        return len(
            self.fx
        )

    @property
    def processor_count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        processadores.
        """

        return len(
            self.processors
        )

    @property
    def scene_count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        cenas.
        """

        return len(
            self.scenes
        )

