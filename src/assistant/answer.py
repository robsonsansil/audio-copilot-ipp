"""
Audio Copilot 
Answer

Representa uma resposta produzida pelo Assistente Técnico.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Answer:
    """
    Representa uma resposta gerada pelo
    Assistente Técnico.
    """

    text: str

    confidence: float = 1.0

    source: str = "Base de Conhecimento"

    @property
    def is_empty(self) -> bool:
        """
        Indica se a resposta está vazia.
        """

        return self.text.strip() == ""

    @property
    def has_content(self) -> bool:
        """
        Indica se existe conteúdo na resposta.
        """

        return not self.is_empty


