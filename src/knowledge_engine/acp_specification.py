"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Especificação
oficial da
biblioteca ACP.

Define o formato,
versionamento e
compatibilidade
dos arquivos de
conhecimento.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)


@dataclass(
    slots=True,
)
class ACPSpecification:
    """
    Especificação
    oficial da
    biblioteca ACP.
    """

    version: str = (
        "1.0"
    )

    required_fields: tuple[
        str,
        ...
    ] = (
        "id",
        "name",
        "category",
    )

    def validate(
        self,
        item: KnowledgeItem,
    ) -> bool:
        """
        Valida um
        KnowledgeItem.
        """

        if (
            not item.id
        ):
            return False

        if (
            not item.name
        ):
            return False

        if (
            not item.category
        ):
            return False

        if (
            item.version
            != self.version
        ):
            return False

        return True

    def is_compatible(
        self,
        version: str,
    ) -> bool:
        """
        Verifica a
        compatibilidade
        entre versões.
        """

        return (
            version
            == self.version
        )

    def schema(
        self,
    ) -> dict[
        str,
        object,
    ]:
        """
        Retorna o
        schema oficial.
        """

        return {
            "version": (
                self.version
            ),
            "required_fields": (
                list(
                    self.required_fields
                )
            ),
        }

