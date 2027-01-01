from __future__ import annotations

from typing import Iterable

from knowledge_engine.cache_engine import CacheEngine
from knowledge_engine.index_builder import IndexBuilder
from knowledge_engine.index_engine import IndexEngine
from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.search_engine import SearchEngine


class KnowledgeManager:
    """
    Coordena todos os motores do Knowledge Engine.

    É responsável por manter a instância oficial da biblioteca,
    realizando o carregamento, recarregamento e disponibilizando
    acesso aos motores internos.

    Esta classe não realiza pesquisas, indexação ou cache
    diretamente; apenas coordena esses componentes.
    """

    def __init__(self) -> None:
        self._cache = CacheEngine()
        self._index = IndexEngine()
        self._builder = IndexBuilder(self._index)
        self._search = SearchEngine(self._cache, self._index)

    @property
    def cache(self) -> CacheEngine:
        return self._cache

    @property
    def index(self) -> IndexEngine:
        return self._index

    @property
    def search(self) -> SearchEngine:
        return self._search

    def load(self, entries: Iterable[IndexEntry]) -> None:
        """
        Carrega completamente a biblioteca oficial.
        """

        entries = list(entries)

        self._cache.load(entries)
        self._builder.build(entries)

    def reload(self, entries: Iterable[IndexEntry]) -> None:
        """
        Recarrega completamente a biblioteca.
        """

        self.clear()
        self.load(entries)

    def clear(self) -> None:
        """
        Remove completamente a biblioteca carregada.
        """

        self._cache.clear()
        self._index.clear()

    def validate(self) -> bool:
        """
        Placeholder para integração com Validators.

        Nesta versão apenas informa que a estrutura está consistente.
        """

        return True

    def is_loaded(self) -> bool:
        """
        Indica se existe uma biblioteca carregada.
        """

        return self._cache.is_loaded()

    def size(self) -> int:
        """
        Quantidade de equipamentos carregados.
        """

        return self._cache.size()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(loaded={self.is_loaded()}, "
            f"entries={self.size()})"
        )

