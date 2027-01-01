"""
==========================================================
Audio Copilot 

knowledge_repository.py

Repositório da Base de Conhecimento.

Responsável pelo carregamento dos arquivos JSON e
pela disponibilização dos itens de conhecimento.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

import json
from pathlib import Path

from ai.models.knowledge_item import KnowledgeItem


class KnowledgeRepository:
    """
    Repositório da Base de Conhecimento.

    Cada arquivo JSON representa uma categoria
    (dynamic, condenser, bass, cajon, etc.).
    """

    def __init__(self, knowledge_path: Path):
        self._knowledge_path = Path(knowledge_path)

        self._items: list[KnowledgeItem] = []

        self.load()

    # ======================================================
    # Carregamento
    # ======================================================

    def load(self) -> None:
        """
        Carrega todos os arquivos JSON existentes
        na pasta de conhecimento.
        """

        self._items.clear()

        if not self._knowledge_path.exists():
            return

        for file in sorted(self._knowledge_path.glob("*.json")):
            self._load_file(file)

    def reload(self) -> None:
        """
        Recarrega toda a base.
        """

        self.load()

    def _load_file(self, file: Path) -> None:
        """
        Carrega um único arquivo JSON.
        """

        with file.open(
            "r",
            encoding="utf-8"
        ) as fp:

            data = json.load(fp)

        for item in data:

            self._items.append(
                KnowledgeItem.from_dict(item)
            )

    # ======================================================
    # Consultas
    # ======================================================

    def all(self) -> list[KnowledgeItem]:
        """
        Retorna todos os itens.
        """

        return list(self._items)

    def count(self) -> int:
        """
        Quantidade de itens.
        """

        return len(self._items)

    def categories(self) -> list[str]:
        """
        Retorna as categorias existentes.
        """

        return sorted({
            item.category
            for item in self._items
        })

    def by_category(
        self,
        category: str
    ) -> list[KnowledgeItem]:
        """
        Retorna os itens de uma categoria.
        """

        category = category.lower()

        return [
            item
            for item in self._items
            if item.category.lower() == category
        ]

    def get(
        self,
        item_id: str
    ) -> KnowledgeItem | None:
        """
        Localiza um item pelo ID.
        """

        for item in self._items:

            if item.id == item_id:
                return item

        return None

    def search(
        self,
        text: str
    ) -> list[KnowledgeItem]:
        """
        Pesquisa textual simples.

        Utiliza o método contains() do modelo.
        """

        text = text.strip()

        if not text:
            return []

        return [
            item
            for item in self._items
            if item.contains(text)
        ]


