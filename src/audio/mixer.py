"""
Audio Copilot 
Mixer

Representa uma mesa de som completa.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from audio.channel import Channel


@dataclass(slots=True)
class Mixer:
    """
    Representa uma mesa de som.
    """

    model: str = ""
    firmware: str = ""

    channels: list[Channel] = field(default_factory=list)

    def add_channel(self, channel: Channel) -> None:
        """
        Adiciona um canal à mesa.
        """
        self.channels.append(channel)

    def get_channel(self, index: int) -> Channel | None:
        """
        Retorna um canal pelo número.
        """

        for channel in self.channels:

            if channel.index == index:
                return channel

        return None

    def get_channel_by_name(self, name: str) -> Channel | None:
        """
        Retorna um canal pelo nome.
        """

        name = name.strip().upper()

        for channel in self.channels:

            if channel.name.strip().upper() == name:
                return channel

        return None

    @property
    def total_channels(self) -> int:
        """
        Retorna a quantidade de canais.
        """
        return len(self.channels)

    @property
    def enabled_channels(self) -> list[Channel]:
        """
        Retorna apenas os canais habilitados.
        """
        return [
            channel
            for channel in self.channels
            if channel.enabled
        ]

    @property
    def muted_channels(self) -> list[Channel]:
        """
        Retorna apenas os canais mutados.
        """
        return [
            channel
            for channel in self.channels
            if channel.muted
        ]

    def clear(self) -> None:
        """
        Remove todos os canais da mesa.
        """
        self.channels.clear()

    def __iter__(self):
        """
        Permite iterar diretamente sobre os canais.
        """
        return iter(self.channels)

    def __len__(self) -> int:
        """
        Retorna a quantidade de canais.
        """
        return len(self.channels)


