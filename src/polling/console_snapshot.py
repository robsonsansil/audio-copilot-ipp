"""
Audio Copilot

Representação do
snapshot completo
do console.

Este objeto
representa uma
leitura única da
mesa de som.

Ele não realiza
qualquer acesso ao
hardware.

Apenas armazena os
dados obtidos pelo
Console Adapter.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)
from typing import (
    Any,
)


@dataclass(
    slots=True,
)
class ConsoleSnapshot:
    """
    Snapshot completo
    do estado do
    console.

    Representa uma
    fotografia do
    estado atual da
    mesa.
    """

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    channels: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    buses: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    effects: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    routing: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    scenes: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    snapshots: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    system: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    metadata: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    @property
    def total_channels(
        self,
    ) -> int:
        """
        Quantidade de
        canais
        armazenados.
        """

        return len(
            self.channels,
        )

    @property
    def total_buses(
        self,
    ) -> int:
        """
        Quantidade de
        buses
        armazenados.
        """

        return len(
            self.buses,
        )

    @property
    def total_effects(
        self,
    ) -> int:
        """
        Quantidade de
        efeitos
        armazenados.
        """

        return len(
            self.effects,
        )

    @property
    def total_routes(
        self,
    ) -> int:
        """
        Quantidade de
        rotas
        armazenadas.
        """

        return len(
            self.routing,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todas as
        informações do
        snapshot.
        """

        self.channels.clear()

        self.buses.clear()

        self.effects.clear()

        self.routing.clear()

        self.scenes.clear()

        self.snapshots.clear()

        self.system.clear()

        self.metadata.clear()

    def is_empty(
        self,
    ) -> bool:
        """
        Indica se o
        snapshot está
        vazio.
        """

        return (
            self.total_channels == 0
            and self.total_buses == 0
            and self.total_effects == 0
            and self.total_routes == 0
            and len(
                self.scenes,
            ) == 0
            and len(
                self.snapshots,
            ) == 0
            and len(
                self.system,
            ) == 0
        )

    def copy(
        self,
    ) -> "ConsoleSnapshot":
        """
        Cria uma cópia
        independente do
        snapshot.
        """

        return ConsoleSnapshot(
            timestamp=self.timestamp,
            channels=dict(
                self.channels,
            ),
            buses=dict(
                self.buses,
            ),
            effects=dict(
                self.effects,
            ),
            routing=dict(
                self.routing,
            ),
            scenes=dict(
                self.scenes,
            ),
            snapshots=dict(
                self.snapshots,
            ),
            system=dict(
                self.system,
            ),
            metadata=dict(
                self.metadata,
            ),
        )

