"""
Audio Copilot 

Define os perfis recomendados
de equalização.
"""

from __future__ import annotations

from enum import Enum


class EqualizationProfile(Enum):
    """
    Perfis suportados pelo
    Audio Copilot.
    """

    VOCAL = "Vocal"

    SPEECH = "Speech"

    ACOUSTIC_GUITAR = "Acoustic Guitar"

    ELECTRIC_GUITAR = "Electric Guitar"

    BASS = "Bass"

    KEYBOARD = "Keyboard"

    CAJON = "Cajon"

    def __str__(
        self,
    ) -> str:
        """
        Retorna o nome do perfil.
        """

        return self.value

