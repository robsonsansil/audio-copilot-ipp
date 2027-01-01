"""
Audio Copilot 
Channel Type

Define os tipos de canais reconhecidos pelo Checklist Inteligente.
"""

from enum import Enum


class ChannelType(Enum):
    """
    Tipos de canais suportados pelo Checklist Inteligente.
    """

    UNKNOWN = "unknown"

    # Vozes
    VOCAL = "vocal"
    PULPIT = "pulpit"

    # Cordas
    ACOUSTIC_GUITAR = "acoustic_guitar"
    ELECTRIC_GUITAR = "electric_guitar"
    BASS = "bass"

    # Teclas
    KEYBOARD = "keyboard"

    # Percussão
    CAJON = "cajon"
    DRUM = "drum"

    # Playback
    PLAYBACK = "playback"
    CLICK = "click"

    # Multimídia
    MEDIA = "media"

    # Ambiente
    AMBIENT = "ambient"

    def __str__(self) -> str:
        return self.value


