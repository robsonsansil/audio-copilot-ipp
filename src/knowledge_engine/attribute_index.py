"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    attribute_index.py

Descrição:
    Índice por atributos.
"""

from __future__ import annotations

from .base_index import BaseIndex
from .index_entry import IndexEntry


class AttributeIndex(BaseIndex):
    """
    Índice de atributos.

    Apenas as CHAVES do dicionário são indexadas.
    Os valores não participam da indexação.
    """

    def extract_keys(self, entry: IndexEntry) -> list[str]:
        """
        Retorna as chaves dos atributos da entrada.
        """
        return list(entry.attributes.keys())

