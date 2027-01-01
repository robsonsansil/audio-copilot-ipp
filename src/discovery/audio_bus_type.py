"""
Audio Copilot 

Tipos de
barramentos
de áudio.
"""

from enum import (
    Enum,
    auto,
)


class AudioBusType(
    Enum,
):
    """
    Enumeração dos
    tipos de
    barramentos de
    áudio suportados
    pelo sistema.

    Utilizada pela
    Discovery Engine
    e pelos módulos
    de Routing.
    """

    MAIN = (
        auto()
    )

    AUX = (
        auto()
    )

    MATRIX = (
        auto()
    )

    FX = (
        auto()
    )

    BROADCAST = (
        auto()
    )

    RECORDING = (
        auto()
    )

    HARDWARE_OUTPUT = (
        auto()
    )

    HEADPHONES = (
        auto()
    )

