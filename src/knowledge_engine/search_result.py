"""
Audio Copilot

M1.7 — Search Engine

Representa o resultado de uma pesquisa.

Esta classe é apenas um objeto de dados.

Não realiza pesquisas.

Não possui regras de negócio.
"""

from dataclasses import dataclass

from .index_entry import IndexEntry


@dataclass(frozen=True, slots=True)
class SearchResult:
    """
    Representa o resultado de uma pesquisa.
    """

    entries: list[IndexEntry]
    count: int

