"""
Audio Copilot

Snapshot de um
canal do console.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)


@dataclass(
    slots=True,
)
class ChannelSnapshot:
    """
    Representa o
    estado completo
    de um canal da
    mesa.
    """

    channel_id: int = (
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

    solo: bool = (
        False
    )

    phantom: bool = (
        False
    )

    polarity: bool = (
        False
    )

    gain: float = (
        0.0
    )

    trim: float = (
        0.0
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

    icon: str = (
        ""
    )

    eq: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    gate: dict[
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

    sends: dict[
        str,
        float,
    ] = field(
        default_factory=dict,
    )

    inserts: dict[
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
        canal para os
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

        self.solo = (
            False
        )

        self.phantom = (
            False
        )

        self.polarity = (
            False
        )

        self.gain = (
            0.0
        )

        self.trim = (
            0.0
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

        self.icon = (
            ""
        )

        self.eq.clear()

        self.gate.clear()

        self.compressor.clear()

        self.sends.clear()

        self.inserts.clear()

        self.metadata.clear()

