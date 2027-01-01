"""
Audio Copilot 
Recommendation

Representa uma recomendação gerada pelo
diagnóstico de microfonia.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Recommendation:
    """
    Representa uma recomendação para reduzir
    o risco de microfonia.
    """

    title: str

    description: str

    action: str | None = None


