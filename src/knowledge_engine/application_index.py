"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    application_index.py

Descrição:
    Índice por aplicação.
"""

from __future__ import annotations

from .base_index import BaseIndex
from .index_entry import IndexEntry


class ApplicationIndex(BaseIndex):
    """
    Índice de aplicações.
    """

    def extract_keys(self, entry: IndexEntry) -> list[str]:
        """
        Retorna a aplicação da entrada.
        """
        return [entry.application]

