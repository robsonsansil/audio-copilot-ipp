"""
Audio Copilot

Snapshot de um
bus do console.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)


@dataclass(
    slots=True,
)
class BusSnapshot:
    """
    Representa o
    estado completo
    de um bus da
    mesa.
    """

    bus_id: int = (
        0
    )

    name: str = (
        ""
    )

    enabled: bool = (
        True
    )

    mute: bool = (
        False
    )

    stereo: bool = (
        False
    )

    fader: float = (
        0.0
    )

    pan: float = (
        0.0
    )

    delay_ms: float = (
        0.0
    )

    color: str = (
        ""
    )

    eq: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    compressor: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    limiter: dict[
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
        Restaura o
        bus para os
        valores padrão.
        """

        self.name = (
            ""
        )

        self.enabled = (
            True
        )

        self.mute = (
            False
        )

        self.stereo = (
            False
        )

        self.fader = (
            0.0
        )

        self.pan = (
            0.0
        )

        self.delay_ms = (
            0.0
        )

        self.color = (
            ""
        )

        self.eq.clear()

        self.compressor.clear()

        self.limiter.clear()

        self.outputs.clear()

        self.metadata.clear()

