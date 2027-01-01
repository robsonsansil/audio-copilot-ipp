"""
Audio Copilot

M1.7 — Search Engine

Classe principal responsável por realizar pesquisas na Biblioteca Oficial.

Utiliza exclusivamente:

- CacheEngine
- IndexEngine

Não lê JSON.

Não grava JSON.

Não cria índices.

Não modifica o cache.
"""

from __future__ import annotations

from typing import Iterable

from .cache_engine import CacheEngine
from .index_engine import IndexEngine
from .index_entry import IndexEntry
from .search_query import SearchQuery
from .search_result import SearchResult
from .search_statistics import SearchStatistics


class SearchEngine:
    """
    Motor oficial de pesquisas da Biblioteca Oficial.
    """

    def __init__(
        self,
        cache_engine: CacheEngine,
        index_engine: IndexEngine,
    ) -> None:
        self._cache = cache_engine
        self._index = index_engine

        self._search_count = 0
        self._last_result_count = 0

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------

    def find(self, key: str) -> list[IndexEntry]:
        """
        Pesquisa uma chave em todos os índices.
        """

        key = self._normalize(key)

        results = self._unique(
            self._index.brand_index.find(key)
            + self._index.model_index.find(key)
            + self._index.category_index.find(key)
            + self._index.application_index.find(key)
            + self._index.tag_index.find(key)
        )

        self._update_statistics(results)

        return results

    def search(self, query: SearchQuery) -> SearchResult:
        """
        Pesquisa composta utilizando interseção dos critérios.
        """

        criteria: list[list[IndexEntry]] = []

        if query.brand:
            criteria.append(self.find_by_brand(query.brand))

        if query.model:
            criteria.append(self.find_by_model(query.model))

        if query.category:
            criteria.append(self.find_by_category(query.category))

        if query.application:
            criteria.append(self.find_by_application(query.application))

        if query.tag:
            criteria.append(self.find_by_tag(query.tag))

        if not criteria:
            self._update_statistics([])
            return SearchResult(entries=[], count=0)

        result = criteria[0]

        for group in criteria[1:]:
            ids = {entry.entry_id for entry in group}
            result = [entry for entry in result if entry.entry_id in ids]

        result = self._unique(result)

        self._update_statistics(result)

        return SearchResult(
            entries=result,
            count=len(result),
        )

    def find_by_brand(self, brand: str) -> list[IndexEntry]:
        result = self._index.brand_index.find(self._normalize(brand))
        self._update_statistics(result)
        return result

    def find_by_model(self, model: str) -> list[IndexEntry]:
        result = self._index.model_index.find(self._normalize(model))
        self._update_statistics(result)
        return result

    def find_by_category(self, category: str) -> list[IndexEntry]:
        result = self._index.category_index.find(self._normalize(category))
        self._update_statistics(result)
        return result

    def find_by_application(self, application: str) -> list[IndexEntry]:
        result = self._index.application_index.find(
            self._normalize(application)
        )
        self._update_statistics(result)
        return result

    def find_by_tag(self, tag: str) -> list[IndexEntry]:
        result = self._index.tag_index.find(self._normalize(tag))
        self._update_statistics(result)
        return result

    def find_similar(self, entry: IndexEntry) -> list[IndexEntry]:
        """
        Considera semelhantes equipamentos da mesma categoria.
        """

        result = [
            item
            for item in self.find_by_category(entry.category)
            if item.entry_id != entry.entry_id
        ]

        self._update_statistics(result)

        return result

    def find_equivalent(self, entry: IndexEntry) -> list[IndexEntry]:
        """
        Considera equivalentes equipamentos com mesma
        categoria e aplicação.
        """

        query = SearchQuery(
            category=entry.category,
            application=entry.application,
        )

        result = [
            item
            for item in self.search(query).entries
            if item.entry_id != entry.entry_id
        ]

        self._update_statistics(result)

        return result

    @property
    def statistics(self) -> SearchStatistics:
        return SearchStatistics(
            search_count=self._search_count,
            last_result_count=self._last_result_count,
        )

    # ------------------------------------------------------------------
    # Métodos privados
    # ------------------------------------------------------------------

    @staticmethod
    def _normalize(value: str) -> str:
        return value.strip().lower()

    @staticmethod
    def _unique(entries: Iterable[IndexEntry]) -> list[IndexEntry]:
        seen: set[str] = set()
        result: list[IndexEntry] = []

        for entry in entries:
            if entry.entry_id not in seen:
                seen.add(entry.entry_id)
                result.append(entry)

        return result

    def _update_statistics(
        self,
        entries: list[IndexEntry],
    ) -> None:
        self._search_count += 1
        self._last_result_count = len(entries)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"search_count={self._search_count}, "
            f"last_result_count={self._last_result_count})"
        )

