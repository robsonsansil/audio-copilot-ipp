"""
Audio Copilot IPP
-----------------
I-102 - Knowledge Engine

API pública do
Knowledge Engine.

Esta classe é a
porta de entrada
utilizada pelos
demais módulos da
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

from knowledge_engine.knowledge_engine import (
    KnowledgeEngine,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)


@dataclass(
    slots=True,
)
class KnowledgeAPI:
    """
    API pública do
    Knowledge
    Engine.
    """

    engine: (
        KnowledgeEngine
    ) = field(
        default_factory=(
            KnowledgeEngine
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

        self.engine.load(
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

        self.engine.reload(
            directory
        )

    def get(
        self,
        item_id: str,
    ) -> KnowledgeItem | None:
        """
        Obtém um item
        pelo ID.
        """

        return (
            self.engine.get(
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
        Pesquisa itens
        da biblioteca.
        """

        return (
            self.engine.search(
                text
            )
        )

    def all(
        self,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Retorna toda a
        biblioteca.
        """

        return (
            self.engine.all()
        )

    @property
    def total_items(
        self,
    ) -> int:
        """
        Total de itens
        carregados.
        """

        return (
            self.engine.total_items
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
            self.engine.is_empty
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os itens da
        biblioteca.
        """

        self.engine.clear()