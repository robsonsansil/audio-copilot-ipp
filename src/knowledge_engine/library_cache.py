"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Cache oficial da
biblioteca de
conhecimento.

Responsável por
armazenar os
KnowledgeItem
em memória.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)


@dataclass(
    slots=True,
)
class LibraryCache:
    """
    Cache da
    biblioteca de
    conhecimento.
    """

    items: dict[
        str,
        KnowledgeItem
    ] = field(
        default_factory=dict,
    )

    def add(
        self,
        item: KnowledgeItem,
    ) -> None:
        """
        Adiciona um
        item ao
        cache.
        """

        self.items[
            item.id
        ] = item

    def get(
        self,
        item_id: str,
    ) -> KnowledgeItem | None:
        """
        Obtém um item
        pelo ID.
        """

        return (
            self.items.get(
                item_id
            )
        )

    def remove(
        self,
        item_id: str,
    ) -> None:
        """
        Remove um
        item do
        cache.
        """

        self.items.pop(
            item_id,
            None,
        )

    def exists(
        self,
        item_id: str,
    ) -> bool:
        """
        Verifica se
        um item
        existe.
        """

        return (
            item_id
            in self.items
        )

    def all(
        self,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Retorna todos
        os itens.
        """

        return list(
            self.items.values()
        )

    @property
    def total_items(
        self,
    ) -> int:
        """
        Total de
        itens.
        """

        return len(
            self.items
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se o
        cache está
        vazio.
        """

        return (
            self.total_items
            == 0
        )

    def count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        itens.
        """

        return (
            self.total_items
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa todo o
        cache.
        """

        self.items.clear()

