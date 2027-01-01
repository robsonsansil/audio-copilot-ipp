"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    model_index.py

Descrição:
    Índice por modelo.
"""

from __future__ import annotations

from .base_index import BaseIndex
from .index_entry import IndexEntry


class ModelIndex(BaseIndex):
    """
    Índice de modelos.
    """

    def extract_keys(self, entry: IndexEntry) -> list[str]:
        """
        Retorna o modelo da entrada.
        """
        return [entry.model]

