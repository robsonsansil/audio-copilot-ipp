"""
Audio Copilot 
Question

Representa uma pergunta realizada ao Assistente Técnico.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Question:
    """
    Representa uma pergunta enviada
    ao Assistente Técnico.
    """

    text: str

    @property
    def normalized(self) -> str:
        """
        Retorna o texto normalizado para
        facilitar o processamento.
        """

        return self.text.strip().lower()

    @property
    def is_empty(self) -> bool:
        """
        Indica se a pergunta está vazia.
        """

        return self.normalized == ""


