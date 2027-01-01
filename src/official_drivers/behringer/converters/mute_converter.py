"""
Audio Copilot

Official Driver Plugin
Behringer

Mute converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BehringerMuteConverter:
    """
    Responsável pela conversão entre o estado de mute
    utilizado pelo Audio Copilot e o formato nativo das
    consoles Behringer.

    Nesta implementação inicial a conversão é direta entre
    valores booleanos.
    """

    def to_native(
        self,
        muted: bool,
    ) -> bool:
        """
        Converte o estado de mute do Audio Copilot para o
        formato utilizado pela console Behringer.
        """

        return bool(muted)

    def from_native(
        self,
        muted: bool,
    ) -> bool:
        """
        Converte o estado de mute da console Behringer para o
        formato utilizado pelo Audio Copilot.
        """

        return bool(muted)

    def toggle(
        self,
        muted: bool,
    ) -> bool:
        """
        Inverte o estado de mute.
        """

        return not bool(muted)

    def is_muted(
        self,
        muted: bool,
    ) -> bool:
        """
        Retorna True quando o canal está em mute.
        """

        return bool(muted)

    def is_unmuted(
        self,
        muted: bool,
    ) -> bool:
        """
        Retorna True quando o canal não está em mute.
        """

        return not bool(muted)
