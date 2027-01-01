"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    index_statistics.py

Descrição:
    Responsável por gerar estatísticas dos índices.
"""

from __future__ import annotations


class IndexStatistics:
    """
    Responsável por fornecer estatísticas dos índices.

    Esta classe não modifica nenhum índice.
    """

    def __init__(self, engine) -> None:
        self._engine = engine

    @property
    def brand_count(self) -> int:
        return self._engine.brand_index.count_keys()

    @property
    def model_count(self) -> int:
        return self._engine.model_index.count_keys()

    @property
    def category_count(self) -> int:
        return self._engine.category_index.count_keys()

    @property
    def application_count(self) -> int:
        return self._engine.application_index.count_keys()

    @property
    def tag_count(self) -> int:
        return self._engine.tag_index.count_keys()

    @property
    def attribute_count(self) -> int:
        return self._engine.attribute_index.count_keys()

    @property
    def entry_count(self) -> int:
        return self._engine.brand_index.count_entries()

    def as_dict(self) -> dict[str, int]:
        """
        Retorna todas as estatísticas em formato de dicionário.
        """
        return {
            "brand_count": self.brand_count,
            "model_count": self.model_count,
            "category_count": self.category_count,
            "application_count": self.application_count,
            "tag_count": self.tag_count,
            "attribute_count": self.attribute_count,
            "entry_count": self.entry_count,
        }

    def __repr__(self) -> str:
        return (
            "IndexStatistics("
            f"brands={self.brand_count}, "
            f"models={self.model_count}, "
            f"categories={self.category_count}, "
            f"applications={self.application_count}, "
            f"tags={self.tag_count}, "
            f"attributes={self.attribute_count}, "
            f"entries={self.entry_count}"
            ")"
        )

