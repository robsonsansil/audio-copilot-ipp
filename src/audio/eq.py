"""
Audio Copilot 
Equalizer

Representa o equalizador paramétrico de um canal.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class EqualizerBand:
    """
    Representa uma banda do equalizador.
    """

    enabled: bool = True

    frequency: float = 1000.0
    gain: float = 0.0
    q: float = 1.0


@dataclass(slots=True)
class Equalizer:
    """
    Representa o equalizador paramétrico de um canal.
    """

    enabled: bool = True

    low: EqualizerBand = field(default_factory=EqualizerBand)
    low_mid: EqualizerBand = field(default_factory=EqualizerBand)
    high_mid: EqualizerBand = field(default_factory=EqualizerBand)
    high: EqualizerBand = field(default_factory=EqualizerBand)

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o equalizador está habilitado.
        """
        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o equalizador está desabilitado.
        """
        return not self.enabled

    def enable(self) -> None:
        """
        Habilita o equalizador.
        """
        self.enabled = True

    def disable(self) -> None:
        """
        Desabilita o equalizador.
        """
        self.enabled = False


