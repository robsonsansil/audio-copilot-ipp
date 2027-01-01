"""
Audio Copilot 
Risk

Níveis de risco de ocorrência de microfonia.
"""

from enum import Enum


class Risk(str, Enum):
    """
    Representa o nível de risco de microfonia.
    """

    LOW = "low"

    MEDIUM = "medium"

    HIGH = "high"

    CRITICAL = "critical"


