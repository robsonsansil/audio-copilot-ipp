"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Gerenciador da
biblioteca oficial.

Responsável por
coordenar o
carregamento,
cache, indexação
e validação da
biblioteca.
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

from knowledge_engine.library_cache import (
    LibraryCache,
)

from knowledge_engine.library_index import (
    LibraryIndex,
)

from knowledge_engine.library_loader import (
    LibraryLoader,
)

from knowledge_engine.library_validator import (
    LibraryValidator,
)


@dataclass(
    slots=True,
)
class LibraryManager:
    """
    Coordena toda
    a biblioteca de
    conhecimento.
    """

    loader: (
        LibraryLoader
    ) = field(
        default_factory=(
            LibraryLoader
        ),
    )

    cache: (
        LibraryCache
    ) = field(
        default_factory=(
            LibraryCache
        ),
    )

    index: (
        LibraryIndex
    ) = field(
        default_factory=(
            LibraryIndex
        ),
    )

    validator: (
        LibraryValidator
    ) = field(
        default_factory=(
            LibraryValidator
        ),
    )

    def load(
        self,
        directory: Path,
    ) -> None:
        """
        Carrega toda
        a biblioteca.
        """

        items = (
            self.loader
            .load_directory(
                directory
            )
        )

        self.cache.clear()

        for item in (
            items
        ):

            if (
                self.validator.validate(
                    item
                )
            ):
                self.cache.add(
                    item
                )

        self.index.build(
            self.cache.all()
        )

    def reload(
        self,
        directory: Path,
    ) -> None:
        """
        Recarrega a
        biblioteca.
        """

        self.load(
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
            self.cache.get(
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
            self.index.search(
                text
            )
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

        return (
            self.cache.all()
        )

    @property
    def total_items(
        self,
    ) -> int:
        """
        Quantidade de
        itens.
        """

        return (
            self.cache.count()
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
            self.cache.is_empty
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa toda a
        biblioteca.
        """

        self.cache.clear()

        self.index.clear()

