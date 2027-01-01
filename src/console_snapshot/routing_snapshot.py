"""
Audio Copilot

Snapshot do
roteamento do
console.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)


@dataclass(
    slots=True,
)
class RoutingSnapshot:
    """
    Representa o
    estado completo
    do roteamento da
    mesa.
    """

    inputs: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    outputs: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    channel_routes: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    bus_routes: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    fx_routes: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    matrix_routes: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    monitor_routes: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    aux_routes: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    dca_routes: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    mute_groups: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    def reset(
        self,
    ) -> None:
        """
        Limpa todo o
        roteamento do
        snapshot.
        """

        self.inputs.clear()

        self.outputs.clear()

        self.channel_routes.clear()

        self.bus_routes.clear()

        self.fx_routes.clear()

        self.matrix_routes.clear()

        self.monitor_routes.clear()

        self.aux_routes.clear()

        self.dca_routes.clear()

        self.mute_groups.clear()

        self.metadata.clear()

