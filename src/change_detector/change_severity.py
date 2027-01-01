"""
Audio Copilot

Níveis de
severidade das
alterações.
"""

from enum import (
    StrEnum,
)


class ChangeSeverity(
    StrEnum,
):
    """
    Representa o
    nível de impacto
    de uma alteração
    detectada pelo
    Change Detector.
    """

    LOW = (
        "low"
    )

    MEDIUM = (
        "medium"
    )

    HIGH = (
        "high"
    )

    CRITICAL = (
        "critical"
    )

