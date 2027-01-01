"""
Audio Copilot 
Aux Send

Representa um envio AUX de um canal.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class AuxSend:
    """
    Representa um envio AUX de um canal.
    """

    bus: int

    enabled: bool = True

    level: float = 0.0

    pre_fader: bool = False

    muted: bool = False

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o envio AUX está habilitado.
        """
        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o envio AUX está desabilitado.
        """
        return not self.enabled

    @property
    def is_pre_fader(self) -> bool:
        """
        Indica se o envio é Pre Fader.
        """
        return self.pre_fader

    @property
    def is_post_fader(self) -> bool:
        """
        Indica se o envio é Post Fader.
        """
        return not self.pre_fader

    def enable(self) -> None:
        """
        Habilita o envio AUX.
        """
        self.enabled = True

    def disable(self) -> None:
        """
        Desabilita o envio AUX.
        """
        self.enabled = False

    def mute(self) -> None:
        """
        Silencia o envio AUX.
        """
        self.muted = True

    def unmute(self) -> None:
        """
        Remove o silêncio do envio AUX.
        """
        self.muted = False

    def set_level(self, level: float) -> None:
        """
        Define o nível do envio AUX.
        """
        self.level = level


