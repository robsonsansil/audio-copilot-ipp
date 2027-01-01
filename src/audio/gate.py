"""
Audio Copilot 
Gate

Representa o Noise Gate de um canal.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Gate:
    """
    Representa o Noise Gate de um canal.
    """

    enabled: bool = False

    threshold: float = 0.0
    attack: float = 0.0
    hold: float = 0.0
    release: float = 0.0

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o Gate está habilitado.
        """
        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o Gate está desabilitado.
        """
        return not self.enabled

    def enable(
        self,
        threshold: float,
        attack: float,
        hold: float,
        release: float,
    ) -> None:
        """
        Habilita o Gate.
        """
        self.enabled = True
        self.threshold = threshold
        self.attack = attack
        self.hold = hold
        self.release = release

    def disable(self) -> None:
        """
        Desabilita o Gate.
        """
        self.enabled = False
        self.threshold = 0.0
        self.attack = 0.0
        self.hold = 0.0
        self.release = 0.0


