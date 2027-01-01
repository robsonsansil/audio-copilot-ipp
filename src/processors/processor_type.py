"""
Audio Copilot 

Tipos de
processadores
de áudio.
"""

from enum import (
    Enum,
)


class ProcessorType(
    Enum,
):
    """
    Tipos de
    processadores
    suportados pelo
    sistema.

    O objetivo deste Enum
    é representar os
    processamentos de
    áudio disponíveis,
    independentemente
    do fabricante do
    console.

    Estes tipos são
    utilizados pelo
    mecanismo de
    diagnóstico,
    recomendações e
    normalização entre
    diferentes mesas
    digitais.
    """

    EQUALIZER = (
        "Equalizer"
    )

    COMPRESSOR = (
        "Compressor"
    )

    GATE = (
        "Gate"
    )

    DE_ESSER = (
        "De-Esser"
    )

    REVERB = (
        "Reverb"
    )

    DELAY = (
        "Delay"
    )

    CHORUS = (
        "Chorus"
    )

    FX = (
        "FX"
    )

    FX_SEND = (
        "FX Send"
    )

    FX_RETURN = (
        "FX Return"
    )
def __str__(
        self,
    ) -> str:
        """
        Retorna a
        descrição do
        tipo de
        processador.
        """

        return (
            self.value
        )



