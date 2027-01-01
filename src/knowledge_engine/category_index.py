"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    category_index.py

Descrição:
    Índice por categoria.
"""

from __future__ import annotations

from .base_index import BaseIndex
from .index_entry import IndexEntry


class CategoryIndex(BaseIndex):
    """
    Índice de categorias.
    """

    def extract_keys(self, entry: IndexEntry) -> list[str]:
        """
        Retorna a categoria da entrada.
        """
        return [entry.category]

