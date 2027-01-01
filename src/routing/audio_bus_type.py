"""
Audio Copilot 

Define os tipos de
barramentos de áudio
suportados pelo sistema.
"""

from enum import Enum


class AudioBusType(Enum):
    """
    Representa o tipo
    de um barramento
    de áudio.
    """

    MAIN = (
        "Main"
    )

    AUX = (
        "Auxiliar"
    )

    MATRIX = (
        "Matrix"
    )

    FX = (
        "FX"
    )

    BROADCAST = (
        "Broadcast"
    )

    RECORDING = (
        "Gravação"
    )

    STREAMING = (
        "Streaming"
    )

    HEADPHONES = (
        "Headphones"
    )

    HARDWARE_OUTPUT = (
        "Saída Física"
    )

    UNKNOWN = (
        "Desconhecido"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna a descrição
        do tipo de barramento.
        """

        return self.value

