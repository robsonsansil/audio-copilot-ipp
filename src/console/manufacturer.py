"""
Audio Copilot 

Define os fabricantes de
consoles de áudio suportados
pelo sistema.
"""

from enum import Enum


class Manufacturer(Enum):
    """
    Representa o fabricante
    de um console de áudio.
    """

    SOUNDCRAFT = (
        "Soundcraft"
    )

    BEHRINGER = (
        "Behringer"
    )

    ALLEN_HEATH = (
        "Allen & Heath"
    )

    YAMAHA = (
        "Yamaha"
    )

    MIDAS = (
        "Midas"
    )

    PRESONUS = (
        "PreSonus"
    )

    TASCAM = (
        "Tascam"
    )

    ZOOM = (
        "Zoom"
    )

    UNKNOWN = (
        "Desconhecido"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna o nome do
        fabricante.
        """

        return self.value

