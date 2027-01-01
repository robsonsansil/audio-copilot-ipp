"""
Audio Copilot

Categorias de
alterações
detectadas.
"""

from enum import (
    StrEnum,
)


class ChangeCategory(
    StrEnum,
):
    """
    Categorias de
    alterações
    identificadas
    pelo Change
    Detector.
    """

    CHANNEL = (
        "channel"
    )

    BUS = (
        "bus"
    )

    OUTPUT = (
        "output"
    )

    PROCESSING = (
        "processing"
    )

    ROUTING = (
        "routing"
    )

    GLOBAL = (
        "global"
    )

