"""
Audio Copilot

I-105.1 — Live Audio Intelligence
Model: AssistanceMode

Representa os modos oficiais de operação do
Live Audio Intelligence.

Responsabilidades:
- identificar o modo operacional;
- padronizar os modos utilizados pela plataforma;
- transportar o modo entre os módulos.

Este modelo não possui regras de negócio.
"""

from enum import Enum


class AssistanceMode(str, Enum):
    """
    Modos oficiais de operação do
    Live Audio Intelligence.
    """

    MONITORING = "monitoring"
    ASSISTED = "assisted"
    SENSITIVE = "sensitive"
    SEMI_AUTOMATIC = "semi_automatic"
    AUTOMATIC = "automatic"

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"AssistanceMode.{self.name}"

