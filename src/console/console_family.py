"""
Audio Copilot 

Define as famílias de
consoles suportadas pelo
sistema.
"""

from enum import Enum


class ConsoleFamily(Enum):
    """
    Representa a família
    de um console de áudio.
    """

    UI = (
        "Ui"
    )

    X32 = (
        "X32"
    )

    WING = (
        "Wing"
    )

    SQ = (
        "SQ"
    )

    CQ = (
        "CQ"
    )

    AVANTIS = (
        "Avantis"
    )

    QU = (
        "Qu"
    )

    TF = (
        "TF"
    )

    DM = (
        "DM"
    )

    CL = (
        "CL"
    )

    QL = (
        "QL"
    )

    STUDIOLIVE = (
        "StudioLive"
    )

    UNKNOWN = (
        "Desconhecida"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna o nome da
        família do console.
        """

        return self.value

