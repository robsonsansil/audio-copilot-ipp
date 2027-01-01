"""
Audio Copilot 
Audio Channel

Representa um canal de entrada da mesa de som.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from audio.aux_send import AuxSend
from audio.compressor import Compressor
from audio.eq import Equalizer
from audio.gate import Gate
from audio.hpf import HighPassFilter
from audio.lpf import LowPassFilter
from audio.phantom import PhantomPower
from checklist.channel_type import ChannelType


@dataclass(slots=True)
class Channel:
    """
    Representa um canal de entrada.
    """

    index: int

    name: str = ""
    assigned_to: str = ""

    type: ChannelType = ChannelType.UNKNOWN

    enabled: bool = True
    muted: bool = False
    solo: bool = False

    gain: float = 0.0
    polarity_inverted: bool = False

    phantom: PhantomPower = field(
        default_factory=PhantomPower
    )

    hpf: HighPassFilter = field(
        default_factory=HighPassFilter
    )

    lpf: LowPassFilter = field(
        default_factory=LowPassFilter
    )

    gate: Gate = field(
        default_factory=Gate
    )

    compressor: Compressor = field(
        default_factory=Compressor
    )

    eq: Equalizer = field(
        default_factory=Equalizer
    )

    aux_sends: list[AuxSend] = field(
        default_factory=list
    )

    @property
    def has_name(self) -> bool:
        """
        Indica se o canal possui nome.
        """
        return bool(self.name.strip())

    @property
    def has_assigned_user(self) -> bool:
        """
        Indica se o canal possui um responsável.
        """
        return bool(self.assigned_to.strip())

    @property
    def display_name(self) -> str:
        """
        Nome amigável utilizado em relatórios.
        """

        if self.has_assigned_user:
            return self.assigned_to

        return self.name

    @property
    def label(self) -> str:
        """
        Retorna uma identificação amigável do canal.
        """

        if self.has_assigned_user:
            return (
                f"{self.assigned_to} "
                f"(CH {self.index:02d})"
            )

        if self.has_name:
            return (
                f"{self.name} "
                f"(CH {self.index:02d})"
            )

        return f"Canal {self.index:02d}"

    @property
    def is_unknown(self) -> bool:
        """
        Indica se o tipo do canal ainda não foi identificado.
        """
        return self.type == ChannelType.UNKNOWN

    def add_aux_send(
        self,
        aux_send: AuxSend,
    ) -> None:
        """
        Adiciona um envio AUX ao canal.
        """
        self.aux_sends.append(aux_send)


