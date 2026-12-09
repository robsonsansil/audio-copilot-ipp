"""
Audio Copilot IPP

Tipos de
processadores
de Ã¡udio.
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
    Ã© representar os
    processamentos de
    Ã¡udio disponÃ­veis,
    independentemente
    do fabricante do
    console.

    Estes tipos sÃ£o
    utilizados pelo
    mecanismo de
    diagnÃ³stico,
    recomendaÃ§Ãµes e
    normalizaÃ§Ã£o entre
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
        descriÃ§Ã£o do
        tipo de
        processador.
        """

        return (
            self.value
        )

