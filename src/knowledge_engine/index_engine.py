"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    index_engine.py

Descrição:
    Classe principal do mecanismo de indexação.
"""

from __future__ import annotations

from .application_index import ApplicationIndex
from .attribute_index import AttributeIndex
from .brand_index import BrandIndex
from .category_index import CategoryIndex
from .index_builder import IndexBuilder
from .index_statistics import IndexStatistics
from .model_index import ModelIndex
from .tag_index import TagIndex


class IndexEngine:
    """
    Classe principal do mecanismo de indexação.

    Reúne todos os índices, o construtor de índices e o
    gerador de estatísticas.
    """

    def __init__(self) -> None:
        self.brand_index = BrandIndex()
        self.model_index = ModelIndex()
        self.category_index = CategoryIndex()
        self.application_index = ApplicationIndex()
        self.tag_index = TagIndex()
        self.attribute_index = AttributeIndex()

        self.builder = IndexBuilder(self)

        self.statistics = IndexStatistics(self)

    def clear(self) -> None:
        """
        Limpa todos os índices.
        """
        self.brand_index.clear()
        self.model_index.clear()
        self.category_index.clear()
        self.application_index.clear()
        self.tag_index.clear()
        self.attribute_index.clear()

    def __repr__(self) -> str:
        return (
            "IndexEngine("
            f"brands={self.brand_index.count_keys()}, "
            f"models={self.model_index.count_keys()}, "
            f"categories={self.category_index.count_keys()}, "
            f"applications={self.application_index.count_keys()}, "
            f"tags={self.tag_index.count_keys()}, "
            f"attributes={self.attribute_index.count_keys()}"
            ")"
        )

