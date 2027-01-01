"""
Audio Copilot

Construtor de
ConsoleSnapshot.
"""

from __future__ import annotations

from console_snapshot.bus_snapshot import (
    BusSnapshot,
)
from console_snapshot.channel_snapshot import (
    ChannelSnapshot,
)
from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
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


class SnapshotBuilder:
    """
    Responsável por
    construir um
    ConsoleSnapshot
    completo.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        construtor.
        """

        self._snapshot = (
            ConsoleSnapshot()
        )

    @property
    def snapshot(
        self,
    ) -> ConsoleSnapshot:
        """
        Retorna o
        snapshot em
        construção.
        """

        return (
            self._snapshot
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia a
        construção do
        snapshot.
        """

        self._snapshot = (
            ConsoleSnapshot()
        )

    def begin(
        self,
    ) -> None:
        """
        Inicia a
        construção do
        snapshot.
        """

        self._snapshot.state = (
            SnapshotState.BUILDING
        )

    def set_metadata(
        self,
        metadata: SnapshotMetadata,
    ) -> None:
        """
        Define os
        metadados.
        """

        self._snapshot.metadata = (
            metadata
        )

    def add_channel(
        self,
        name: str,
        channel: ChannelSnapshot,
    ) -> None:
        """
        Adiciona um
        canal.
        """

        self._snapshot.channels[
            name
        ] = channel

    def add_bus(
        self,
        name: str,
        bus: BusSnapshot,
    ) -> None:
        """
        Adiciona um
        bus.
        """

        self._snapshot.buses[
            name
        ] = bus

    def add_fx(
        self,
        name: str,
        fx: FxSnapshot,
    ) -> None:
        """
        Adiciona um
        FX.
        """

        self._snapshot.fx[
            name
        ] = fx

    def add_processor(
        self,
        name: str,
        processor: (
            ProcessorSnapshot
        ),
    ) -> None:
        """
        Adiciona um
        processador.
        """

        self._snapshot.processors[
            name
        ] = processor

    def set_routing(
        self,
        routing: RoutingSnapshot,
    ) -> None:
        """
        Define o
        roteamento.
        """

        self._snapshot.routing = (
            routing
        )

    def add_scene(
        self,
        name: str,
        scene: SceneSnapshot,
    ) -> None:
        """
        Adiciona uma
        cena.
        """

        self._snapshot.scenes[
            name
        ] = scene

    def set_global(
        self,
        name: str,
        value: object,
    ) -> None:
        """
        Define um
        parâmetro
        global.
        """

        self._snapshot.globals[
            name
        ] = value

    def set_metadata_value(
        self,
        name: str,
        value: object,
    ) -> None:
        """
        Define um
        metadado
        adicional.
        """

        self._snapshot.metadata_extra[
            name
        ] = value

    def finish(
        self,
    ) -> ConsoleSnapshot:
        """
        Finaliza a
        construção do
        snapshot.
        """

        self._snapshot.state = (
            SnapshotState.READY
        )

        return (
            self._snapshot
        )

