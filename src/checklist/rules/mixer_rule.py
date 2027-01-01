"""
Audio Copilot 
Mixer Rule

Classe base para regras que analisam a mesa de som.
"""

from __future__ import annotations

from abc import abstractmethod

from audio.channel import Channel
from audio.mixer import Mixer
from checklist.rules.base_rule import BaseRule


class MixerRule(BaseRule):
    """
    Classe base para regras que trabalham sobre a mesa de som.
    """

    @property
    def mixer(self) -> Mixer:
        """
        Retorna a mesa de som em análise.
        """
        if not isinstance(self.context, Mixer):
            raise TypeError(
                "O contexto da regra deve ser uma instância de Mixer."
            )

        return self.context

    @property
    def channels(self) -> list[Channel]:
        """
        Retorna todos os canais da mesa.
        """
        return self.mixer.channels

    @abstractmethod
    def validate(self) -> None:
        """
        Implementa a validação da regra.
        """
        raise NotImplementedError


