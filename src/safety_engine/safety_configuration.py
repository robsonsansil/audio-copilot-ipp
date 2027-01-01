"""
safety_configuration.py

Configuração do Safety Engine.

Este módulo centraliza os parâmetros básicos utilizados pelo mecanismo
de segurança para validar ações automáticas antes de sua execução.

Nesta primeira versão (I-108), a configuração define apenas o modo de
operação e o nível mínimo de confiança exigido para permitir uma ação.

Novos parâmetros poderão ser adicionados em sprints futuras sem quebrar
a arquitetura do módulo.
"""

from __future__ import annotations

from dataclasses import dataclass

from .safety_mode import SafetyMode


@dataclass(slots=True)
class SafetyConfiguration:
    """
    Configuração do Safety Engine.
    """

    mode: SafetyMode = SafetyMode.MONITORING
    minimum_confidence: float = 0.80

    def __post_init__(self) -> None:
        """
        Valida a configuração.
        """
        if not isinstance(self.mode, SafetyMode):
            raise TypeError("Mode must be a SafetyMode.")

        if not isinstance(self.minimum_confidence, (int, float)):
            raise TypeError("Minimum confidence must be numeric.")

        self.minimum_confidence = float(self.minimum_confidence)

        if not 0.0 <= self.minimum_confidence <= 1.0:
            raise ValueError(
                "Minimum confidence must be between 0.0 and 1.0."
            )

