"""
Audio Copilot 

Tipos de destinos
de monitoramento.
"""

from enum import (
    Enum,
)


class MonitorDestinationType(
    Enum,
):
    """
    Tipos de destinos de
    monitoramento
    suportados pelo
    sistema.

    O objetivo deste Enum
    é representar o papel
    do destino de áudio,
    independentemente do
    fabricante do console.
    """

    PASTOR_MONITOR = (
        "Monitor Pastor"
    )

    VOCAL_MONITOR = (
        "Monitor Vocal"
    )

    BAND_MONITOR = (
        "Monitor Banda"
    )

    IN_EAR_INDIVIDUAL = (
        "In-ear Individual"
    )

    IN_EAR_SHARED = (
        "In-ear Compartilhado"
    )

    SIDE_FILL = (
        "Side Fill"
    )

    CUE_MONITOR = (
        "Cue Monitor"
    )

    CUSTOM = (
        "Personalizado"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna a descrição
        do tipo de destino.
        """

        return (
            self.value
        )

