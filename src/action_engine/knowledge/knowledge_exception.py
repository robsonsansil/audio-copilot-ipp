"""
Audio Copilot
Action Engine - M2.9

Knowledge Exception
"""

from __future__ import annotations


class KnowledgeError(Exception):
    """
    Exceção base da integração entre o Action Engine
    e o Knowledge Engine.

    Todas as falhas relacionadas à camada de integração
    deverão utilizar esta exceção.
    """

    def __repr__(self) -> str:
        """Representação textual."""
        return f"KnowledgeError({self.args!r})"

