"""
decision_configuration.py

Configuração do Decision Engine.

Esta classe centraliza os parâmetros utilizados pelo mecanismo de
tomada de decisão. Ela não implementa regras de negócio; apenas
armazena valores que podem ser utilizados pelo DecisionEngine e pelo
DecisionValidator.

Os valores padrão foram definidos para atender ao comportamento esperado
do Sprint I-106.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DecisionConfiguration:
    """
    Configuração utilizada pelo Decision Engine.
    """

    minimum_confidence: float = 0.50
    maximum_action_parameters: int = 20
    allow_empty_reason: bool = False
    enable_validation: bool = True

    def __post_init__(self) -> None:
        if not 0.0 <= self.minimum_confidence <= 1.0:
            raise ValueError(
                "minimum_confidence must be between 0.0 and 1.0."
            )

        if self.maximum_action_parameters < 0:
            raise ValueError(
                "maximum_action_parameters cannot be negative."
            )

    def __str__(self) -> str:
        return (
            "DecisionConfiguration("
            f"minimum_confidence={self.minimum_confidence}, "
            f"maximum_action_parameters={self.maximum_action_parameters}, "
            f"allow_empty_reason={self.allow_empty_reason}, "
            f"enable_validation={self.enable_validation}"
            ")"
        )

