"""
priority.py

Define o nível de prioridade utilizado pelo Decision Engine.

A classe Priority encapsula um valor inteiro que representa a
importância relativa de uma decisão. Quanto maior o valor, maior
a prioridade.

A classe é imutável, comparável e hashable, podendo ser utilizada
em coleções ordenadas, dicionários e conjuntos.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, order=True, slots=True)
class Priority:
    """
    Representa a prioridade de uma decisão.
    """

    value: int

    def __post_init__(self) -> None:
        if self.value < 0:
            raise ValueError("Priority cannot be negative.")

    @classmethod
    def low(cls) -> "Priority":
        """
        Retorna uma prioridade baixa.
        """
        return cls(10)

    @classmethod
    def medium(cls) -> "Priority":
        """
        Retorna uma prioridade média.
        """
        return cls(50)

    @classmethod
    def high(cls) -> "Priority":
        """
        Retorna uma prioridade alta.
        """
        return cls(90)

    @classmethod
    def critical(cls) -> "Priority":
        """
        Retorna uma prioridade crítica.
        """
        return cls(100)

    @property
    def is_low(self) -> bool:
        return self.value <= 25

    @property
    def is_medium(self) -> bool:
        return 25 < self.value <= 75

    @property
    def is_high(self) -> bool:
        return self.value > 75

    def __int__(self) -> int:
        return self.value

    def __str__(self) -> str:
        return str(self.value)

