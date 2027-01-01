"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    tag_index.py

Descrição:
    Índice por tags.
"""

from __future__ import annotations

from .base_index import BaseIndex
from .index_entry import IndexEntry


class TagIndex(BaseIndex):
    """
    Índice de tags.
    """

    def extract_keys(self, entry: IndexEntry) -> list[str]:
        """
        Retorna todas as tags da entrada.
        """
        return entry.tags

