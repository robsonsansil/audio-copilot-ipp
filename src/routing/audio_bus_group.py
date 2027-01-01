"""
Audio Copilot 

Define os grupos de
barramentos de áudio
suportados pelo sistema.
"""

from enum import Enum


class AudioBusGroup(Enum):
    """
    Representa o grupo
    funcional de um
    barramento de áudio.
    """

    MAIN = (
        "Main"
    )

    MONITOR = (
        "Monitor"
    )

    EFFECTS = (
        "Efeitos"
    )

    RECORDING = (
        "Gravação"
    )

    BROADCAST = (
        "Broadcast"
    )

    STREAMING = (
        "Streaming"
    )

    OUTPUT = (
        "Saídas"
    )

    OTHER = (
        "Outro"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna a descrição
        do grupo.
        """

        return self.value

