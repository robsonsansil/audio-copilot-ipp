"""
==========================================================
Audio Copilot 

knowledge_service.py

Serviço da Base de Conhecimento.

Responsável pelas regras de negócio relacionadas
à Base de Conhecimento.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.knowledge_item import KnowledgeItem
from ai.repositories.knowledge_repository import KnowledgeRepository


class KnowledgeService:
    """
    Serviço da Base de Conhecimento.

    Esta classe concentra toda a lógica utilizada
    pela IA para localizar informações técnicas.

    O repositório apenas fornece os dados.

    Toda a inteligência permanece aqui.
    """

    def __init__(
        self,
        repository: KnowledgeRepository
    ) -> None:

        self._repository = repository

    # ======================================================
    # Informações gerais
    # ======================================================

    def count(self) -> int:
        """
        Retorna a quantidade de itens cadastrados.
        """

        return self._repository.count()

    def categories(self) -> list[str]:
        """
        Retorna todas as categorias disponíveis.
        """

        return self._repository.categories()

    def all(self) -> list[KnowledgeItem]:
        """
        Retorna todos os itens.
        """

        return self._repository.all()

    # ======================================================
    # Consultas
    # ======================================================

    def get(
        self,
        item_id: str
    ) -> KnowledgeItem | None:
        """
        Localiza um item pelo ID.
        """

        return self._repository.get(item_id)

    def by_category(
        self,
        category: str
    ) -> list[KnowledgeItem]:
        """
        Retorna todos os itens de uma categoria.
        """

        return self._repository.by_category(category)

    def search(
        self,
        text: str
    ) -> list[KnowledgeItem]:
        """
        Pesquisa textual.

        A busca é realizada utilizando:

        - título
        - descrição
        - aliases
        - keywords
        - tags
        """

        return self._repository.search(text)

    # ======================================================
    # Pesquisa inteligente
    # ======================================================

    def find_best_match(
        self,
        text: str
    ) -> KnowledgeItem | None:
        """
        Localiza o item mais adequado para uma consulta.

        Prioridade:

        1) correspondência exata do título
        2) aliases
        3) keywords
        4) pesquisa textual
        5) prioridade do item
        """

        text = text.strip()

        if not text:
            return None

        # Correspondência direta
        for item in self._repository.all():

            if item.matches(text):
                return item

        # Pesquisa textual
        matches = self.search(text)

        if not matches:
            return None

        matches.sort(
            key=lambda item: item.priority,
            reverse=True
        )

        return matches[0]

    # ======================================================
    # Utilidades
    # ======================================================

    def exists(
        self,
        item_id: str
    ) -> bool:
        """
        Verifica se um item existe.
        """

        return self.get(item_id) is not None

    def reload(self) -> None:
        """
        Recarrega a base de conhecimento.
        """

        self._repository.reload()


