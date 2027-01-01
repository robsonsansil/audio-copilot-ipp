"""
Audio Copilot 
Compressor

Representa o compressor de um canal.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Compressor:
    """
    Representa o compressor de um canal.
    """

    enabled: bool = False

    threshold: float = 0.0
    ratio: float = 1.0
    attack: float = 0.0
    release: float = 0.0
    makeup_gain: float = 0.0

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o compressor está habilitado.
        """
        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o compressor está desabilitado.
        """
        return not self.enabled

    def enable(
        self,
        threshold: float,
        ratio: float,
        attack: float,
        release: float,
        makeup_gain: float = 0.0,
    ) -> None:
        """
        Habilita o compressor.
        """
        self.enabled = True
        self.threshold = threshold
        self.ratio = ratio
        self.attack = attack
        self.release = release
        self.makeup_gain = makeup_gain

    def disable(self) -> None:
        """
        Desabilita o compressor.
        """
        self.enabled = False
        self.threshold = 0.0
        self.ratio = 1.0
        self.attack = 0.0
        self.release = 0.0
        self.makeup_gain = 0.0


