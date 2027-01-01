"""
Audio Copilot 
Severity

Níveis de severidade do diagnóstico de microfonia.
"""

from enum import Enum


class Severity(str, Enum):
    """
    Representa a severidade da microfonia detectada.
    """

    LOW = "low"

    MODERATE = "moderate"

    SEVERE = "severe"

    EXTREME = "extreme"


