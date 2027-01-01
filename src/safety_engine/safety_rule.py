"""
safety_rule.py

Representa uma regra de segurança utilizada pelo Safety Engine.

Cada regra descreve uma validação aplicada antes da execução de uma
ação automática, permitindo que o sistema impeça operações que possam
colocar a instalação em risco.

Nesta sprint (I-108), a regra possui apenas sua identificação e estado
de habilitação. A lógica de validação será expandida em sprints futuras.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class SafetyRule:
    """
    Representa uma regra de segurança.
    """

    name: str
    enabled: bool = True

    def __post_init__(self) -> None:
        """
        Valida os dados básicos da regra.
        """
        self.name = self.name.strip()

        if not self.name:
            raise ValueError("Rule name cannot be empty.")

