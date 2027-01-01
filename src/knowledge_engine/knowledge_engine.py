"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Motor principal do
Knowledge Engine.

Disponibiliza toda
a base oficial de
conhecimento para
o restante da
plataforma.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from pathlib import (
    Path,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)

from knowledge_engine.library_manager import (
    LibraryManager,
)


@dataclass(
    slots=True,
)
class KnowledgeEngine:
    """
    Motor principal
    da Base de
    Conhecimento.
    """

    manager: (
        LibraryManager
    ) = field(
        default_factory=(
            LibraryManager
        ),
    )

    def load(
        self,
        directory: Path,
    ) -> None:
        """
        Carrega a
        biblioteca.
        """

        self.manager.load(
            directory
        )

    def reload(
        self,
        directory: Path,
    ) -> None:
        """
        Recarrega a
        biblioteca.
        """

        self.manager.reload(
            directory
        )

    def get(
        self,
        item_id: str,
    ) -> KnowledgeItem | None:
        """
        Localiza um
        item pelo ID.
        """

        return (
            self.manager.get(
                item_id
            )
        )

    def search(
        self,
        text: str,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Pesquisa um
        item.
        """

        return (
            self.manager.search(
                text
            )
        )

    def all(
        self,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Retorna toda
        a biblioteca.
        """

        return (
            self.manager.all()
        )

    @property
    def total_items(
        self,
    ) -> int:
        """
        Quantidade de
        itens da
        biblioteca.
        """

        return (
            self.manager.total_items
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se a
        biblioteca
        está vazia.
        """

        return (
            self.manager.is_empty
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa toda a
        biblioteca.
        """

        self.manager.clear()

