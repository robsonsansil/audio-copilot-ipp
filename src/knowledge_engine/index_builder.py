"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    index_builder.py

Descrição:
    Responsável por construir todos os índices.
"""

from __future__ import annotations

from .index_entry import IndexEntry


class IndexBuilder:
    """
    Responsável por construir todos os índices do mecanismo.
    """

    def __init__(self, engine) -> None:
        self._engine = engine

    def build(self, entries: list[IndexEntry]) -> None:
        """
        Reconstrói completamente todos os índices.
        """

        self._engine.clear()

        for entry in entries:
            self._engine.brand_index.add_entry(entry)
            self._engine.model_index.add_entry(entry)
            self._engine.category_index.add_entry(entry)
            self._engine.application_index.add_entry(entry)
            self._engine.tag_index.add_entry(entry)
            self._engine.attribute_index.add_entry(entry)

    def __repr__(self) -> str:
        return "IndexBuilder()"

