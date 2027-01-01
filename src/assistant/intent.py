"""
Audio Copilot 
Intent

Representa a intenção identificada pelo
Assistente Técnico a partir de uma pergunta.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Intent:
    """
    Representa a intenção extraída
    da pergunta do usuário.
    """

    name: str

    confidence: float = 1.0

    @property
    def is_unknown(self) -> bool:
        """
        Indica se a intenção é desconhecida.
        """

        return self.name == "unknown"

    @property
    def is_known(self) -> bool:
        """
        Indica se a intenção foi reconhecida.
        """

        return not self.is_unknown

    @staticmethod
    def unknown() -> "Intent":
        """
        Cria uma intenção desconhecida.
        """

        return Intent(
            name="unknown",
            confidence=0.0,
        )


