"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Validador da
biblioteca de
conhecimento.

Responsável por
garantir que todos
os KnowledgeItem
estejam em
conformidade com
a ACP Specification.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from knowledge_engine.acp_specification import (
    ACPSpecification,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)


@dataclass(
    slots=True,
)
class LibraryValidator:
    """
    Valida itens da
    biblioteca.
    """

    specification: (
        ACPSpecification
    ) = field(
        default_factory=(
            ACPSpecification
        ),
    )

    def validate(
        self,
        item: KnowledgeItem,
    ) -> bool:
        """
        Valida um
        único item.
        """

        return (
            self.specification.validate(
                item
            )
        )

    def validate_all(
        self,
        items: list[
            KnowledgeItem
        ],
    ) -> bool:
        """
        Valida todos
        os itens.
        """

        return all(
            self.validate(
                item
            )
            for item
            in items
        )

    def invalid_items(
        self,
        items: list[
            KnowledgeItem
        ],
    ) -> list[
        KnowledgeItem
    ]:
        """
        Retorna os
        itens
        inválidos.
        """

        return [
            item
            for item
            in items
            if not self.validate(
                item
            )
        ]

    def valid_items(
        self,
        items: list[
            KnowledgeItem
        ],
    ) -> list[
        KnowledgeItem
    ]:
        """
        Retorna os
        itens
        válidos.
        """

        return [
            item
            for item
            in items
            if self.validate(
                item
            )
        ]

    def count_valid(
        self,
        items: list[
            KnowledgeItem
        ],
    ) -> int:
        """
        Conta os
        itens
        válidos.
        """

        return len(
            self.valid_items(
                items
            )
        )

    def count_invalid(
        self,
        items: list[
            KnowledgeItem
        ],
    ) -> int:
        """
        Conta os
        itens
        inválidos.
        """

        return len(
            self.invalid_items(
                items
            )
        )

