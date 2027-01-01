"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Responsável pela
indexação e
pesquisa da
biblioteca de
conhecimento.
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
class LibraryIndex:
    """
    Índice da
    biblioteca.
    """

    items: list[
        KnowledgeItem
    ] = field(
        default_factory=list,
    )

    def build(
        self,
        items: list[
            KnowledgeItem
        ],
    ) -> None:
        """
        Constrói o
        índice.
        """

        self.items = list(
            items
        )

    def find_by_id(
        self,
        item_id: str,
    ) -> KnowledgeItem | None:
        """
        Localiza um
        item pelo ID.
        """

        for item in (
            self.items
        ):

            if (
                item.id
                == item_id
            ):
                return item

        return None

    def find_by_name(
        self,
        name: str,
    ) -> KnowledgeItem | None:
        """
        Localiza um
        item pelo
        nome.
        """

        value = (
            name.lower()
        )

        for item in (
            self.items
        ):

            if (
                item.name
                .lower()
                == value
            ):
                return item

        return None

    def find_by_category(
        self,
        category: str,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Localiza todos
        os itens de
        uma categoria.
        """

        value = (
            category
            .lower()
        )

        return [
            item
            for item
            in self.items
            if (
                item.category
                .lower()
                == value
            )
        ]

    def find_by_manufacturer(
        self,
        manufacturer: str,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Localiza todos
        os itens de um
        fabricante.
        """

        value = (
            manufacturer
            .lower()
        )

        return [
            item
            for item
            in self.items
            if (
                item.manufacturer
                .lower()
                == value
            )
        ]

    def search(
        self,
        text: str,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Pesquisa
        textual.
        """

        return [
            item
            for item
            in self.items
            if (
                item.contains(
                    text
                )
            )
        ]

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

    def clear(
        self,
    ) -> None:
        """
        Limpa o
        índice.
        """

        self.items.clear()

