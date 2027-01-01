"""
Audio Copilot 

Define os modos de envio
dos barramentos de áudio.
"""

from enum import Enum


class SendMode(Enum):
    """
    Representa o modo de envio
    utilizado por um barramento
    de áudio.
    """

    PRE_FADER = (
        "Pre-Fader"
    )

    POST_FADER = (
        "Post-Fader"
    )

    PRE_EQ = (
        "Pre-EQ"
    )

    POST_EQ = (
        "Post-EQ"
    )

    PRE_DYNAMICS = (
        "Pre-Dynamics"
    )

    POST_DYNAMICS = (
        "Post-Dynamics"
    )

    FIXED = (
        "Fixo"
    )

    UNKNOWN = (
        "Desconhecido"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna a descrição
        do modo de envio.
        """

        return self.value

