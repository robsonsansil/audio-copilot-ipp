from __future__ import annotations

from knowledge_engine.knowledge_manager import KnowledgeManager
from knowledge_engine.search_query import SearchQuery
from knowledge_engine.search_result import SearchResult


class KnowledgeAPI:
    """
    Interface pública oficial do Knowledge Engine.

    A KnowledgeAPI atua como uma fachada (Facade Pattern),
    encapsulando todos os motores internos do Knowledge Engine.

    Nenhum módulo externo deve acessar diretamente:

    - Repository
    - Validators
    - Cache Engine
    - Index Engine
    - Search Engine

    Toda interação deverá ocorrer exclusivamente através desta API.
    """

    def __init__(self, manager: KnowledgeManager | None = None) -> None:
        self._manager = manager or KnowledgeManager()

    @property
    def manager(self) -> KnowledgeManager:
        """
        Retorna o KnowledgeManager utilizado pela API.
        """
        return self._manager

    def load(self, entries) -> None:
        """
        Carrega completamente a biblioteca.
        """
        self._manager.load(entries)

    def reload(self, entries) -> None:
        """
        Recarrega completamente a biblioteca.
        """
        self._manager.reload(entries)

    def validate(self) -> bool:
        """
        Executa a validação da biblioteca.
        """
        return self._manager.validate()

    def search(self, query: SearchQuery) -> SearchResult:
        """
        Executa uma pesquisa composta.
        """
        return self._manager.search.search(query)

    def find(self, key: str):
        """
        Executa uma pesquisa simples.
        """
        return self._manager.search.find(key)

    def get(self, entry_id: str):
        """
        Obtém um equipamento pelo entry_id.
        """
        return self._manager.cache.get(entry_id)

    def list_brands(self) -> list[str]:
        """
        Lista todas as marcas.
        """
        return self._manager.index.brand_index.keys()

    def list_models(self) -> list[str]:
        """
        Lista todos os modelos.
        """
        return self._manager.index.model_index.keys()

    def list_categories(self) -> list[str]:
        """
        Lista todas as categorias.
        """
        return self._manager.index.category_index.keys()

    def list_applications(self) -> list[str]:
        """
        Lista todas as aplicações.
        """
        return self._manager.index.application_index.keys()

    def list_tags(self) -> list[str]:
        """
        Lista todas as tags.
        """
        return self._manager.index.tag_index.keys()

    def is_loaded(self) -> bool:
        """
        Indica se a biblioteca encontra-se carregada.
        """
        return self._manager.is_loaded()

    def size(self) -> int:
        """
        Quantidade de equipamentos carregados.
        """
        return self._manager.size()

    def statistics(self) -> dict:
        """
        Retorna estatísticas consolidadas da Biblioteca Oficial.
        """
        index = self._manager.index
        search = self._manager.search.statistics

        return {
            "entry_count": self._manager.size(),
            "loaded": self._manager.is_loaded(),
            "brand_count": index.brand_index.count_keys(),
            "model_count": index.model_index.count_keys(),
            "category_count": index.category_index.count_keys(),
            "application_count": index.application_index.count_keys(),
            "tag_count": index.tag_index.count_keys(),
            "attribute_count": index.attribute_index.count_keys(),
            "search_count": search.search_count,
            "last_result_count": search.last_result_count,
        }

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(loaded={self.is_loaded()}, "
            f"entries={self.size()})"
        )

