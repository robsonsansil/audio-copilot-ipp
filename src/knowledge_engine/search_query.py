"""
Audio Copilot

M1.7 — Search Engine

Representa uma consulta ao Search Engine.

Esta classe é apenas um objeto de dados.

Não realiza pesquisas.

Não possui regras de negócio.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SearchQuery:
    """
    Representa uma consulta ao Search Engine.
    """

    brand: str | None = None
    model: str | None = None
    category: str | None = None
    application: str | None = None
    tag: str | None = None

