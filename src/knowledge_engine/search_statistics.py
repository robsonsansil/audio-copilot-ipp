"""
Audio Copilot

M1.7 — Search Engine

Representa as estatísticas do Search Engine.

Esta classe é apenas um objeto de dados.

Não modifica dados.

Não realiza pesquisas.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SearchStatistics:
    """
    Representa as estatísticas do Search Engine.
    """

    search_count: int
    last_result_count: int

