"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    brand_index.py

Descrição:
    Índice por fabricante.
"""

from __future__ import annotations

from .base_index import BaseIndex
from .index_entry import IndexEntry


class BrandIndex(BaseIndex):
    """
    Índice de fabricantes.
    """

    def extract_keys(self, entry: IndexEntry) -> list[str]:
        """
        Retorna o fabricante da entrada.
        """
        return [entry.brand]

