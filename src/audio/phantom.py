"""
Audio Copilot 
Phantom Power

Representa a alimentação Phantom Power (+48V) de um canal.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class PhantomPower:
    """
    Representa o estado do Phantom Power (+48V).
    """

    enabled: bool = False

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o Phantom Power está habilitado.
        """
        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o Phantom Power está desabilitado.
        """
        return not self.enabled

    def enable(self) -> None:
        """
        Habilita o Phantom Power.
        """
        self.enabled = True

    def disable(self) -> None:
        """
        Desabilita o Phantom Power.
        """
        self.enabled = False

    def toggle(self) -> None:
        """
        Alterna o estado do Phantom Power.
        """
        self.enabled = not self.enabled


