"""
learning_record.py

Entidade que representa um registro de aprendizagem produzido pelo
Learning Engine.

Cada registro descreve um conhecimento aprendido localmente pela
instalação, permitindo que o sistema adapte seu comportamento ao longo
do tempo sem modificar a Biblioteca Oficial.

O LearningRecord é uma estrutura de dados simples, independente de
fabricantes e totalmente auditável.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class LearningRecord:
    """
    Representa um conhecimento aprendido pelo Learning Engine.
    """

    category: str
    key: str
    value: str

    def __post_init__(self) -> None:
        """
        Valida os dados básicos do registro.
        """
        self.category = self.category.strip()
        self.key = self.key.strip()
        self.value = self.value.strip()

        if not self.category:
            raise ValueError("Category cannot be empty.")

        if not self.key:
            raise ValueError("Key cannot be empty.")

        if not self.value:
            raise ValueError("Value cannot be empty.")

