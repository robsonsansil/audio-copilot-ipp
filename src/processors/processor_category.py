"""
Audio Copilot 

Categorias de
processadores
de áudio.
"""

from enum import (
    Enum,
)


class ProcessorCategory(
    Enum,
):
    """
    Categorias de
    processadores
    suportadas pelo
    Audio Copilot.

    A categoria indica
    onde o processador
    atua dentro do
    fluxo de áudio,
    permitindo que a IA
    trate fabricantes
    diferentes de forma
    padronizada.
    """

    INPUT = (
        "Input"
    )

    DYNAMICS = (
        "Dynamics"
    )

    FILTER = (
        "Filter"
    )

    EQUALIZATION = (
        "Equalization"
    )

    EFFECTS = (
        "Effects"
    )

    ROUTING = (
        "Routing"
    )

    OUTPUT = (
        "Output"
    )

    MASTER = (
        "Master"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna a
        descrição da
        categoria.
        """

        return (
            self.value
        )

