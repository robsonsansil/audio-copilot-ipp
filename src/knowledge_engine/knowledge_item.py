"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Objeto central da
Base Oficial de
Conhecimento.

Representa qualquer
item técnico da
biblioteca ACP.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)


@dataclass(
    slots=True,
)
class KnowledgeItem:
    """
    Representa um
    item da
    biblioteca
    oficial.
    """

    id: str

    name: str

    category: str

    subcategory: str = (
        ""
    )

    manufacturer: str = (
        ""
    )

    model: str = (
        ""
    )

    summary: str = (
        ""
    )

    tags: list[
        str
    ] = field(
        default_factory=list,
    )

    keywords: list[
        str
    ] = field(
        default_factory=list,
    )

    aliases: list[
        str
    ] = field(
        default_factory=list,
    )

    related: list[
        str
    ] = field(
        default_factory=list,
    )

    references: list[
        str
    ] = field(
        default_factory=list,
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    version: str = (
        "1.0"
    )

    priority: int = (
        0
    )

    def matches(
        self,
        text: str,
    ) -> bool:
        """
        Pesquisa
        exata.
        """

        value = (
            text
            .strip()
            .lower()
        )

        if (
            self.name.lower()
            == value
        ):
            return True

        if (
            value
            in (
                alias.lower()
                for alias
                in self.aliases
            )
        ):
            return True

        if (
            value
            in (
                keyword.lower()
                for keyword
                in self.keywords
            )
        ):
            return True

        return False

    def contains(
        self,
        text: str,
    ) -> bool:
        """
        Pesquisa
        textual.
        """

        return (
            text.lower()
            in self.search_text
        )

    @property
    def search_text(
        self,
    ) -> str:
        """
        Texto usado
        para pesquisa.
        """

        fields: list[
            str
        ] = [
            self.name,
            self.category,
            self.subcategory,
            self.manufacturer,
            self.model,
            self.summary,
            *self.tags,
            *self.keywords,
            *self.aliases,
        ]

        for (
            value
        ) in (
            self.metadata
            .values()
        ):

            fields.append(
                str(
                    value
                )
            )

        return (
            " ".join(
                fields
            ).lower()
        )

    def to_dict(
        self,
    ) -> dict[
        str,
        object,
    ]:
        """
        Exporta o
        item.
        """

        return {
            "id": (
                self.id
            ),
            "name": (
                self.name
            ),
            "category": (
                self.category
            ),
            "subcategory": (
                self.subcategory
            ),
            "manufacturer": (
                self.manufacturer
            ),
            "model": (
                self.model
            ),
            "summary": (
                self.summary
            ),
            "tags": (
                self.tags
            ),
            "keywords": (
                self.keywords
            ),
            "aliases": (
                self.aliases
            ),
            "related": (
                self.related
            ),
            "references": (
                self.references
            ),
            "metadata": (
                self.metadata
            ),
            "version": (
                self.version
            ),
            "priority": (
                self.priority
            ),
        }

    @classmethod
    def from_dict(
        cls,
        data: dict[
            str,
            object,
        ],
    ) -> "KnowledgeItem":
        """
        Cria um item
        a partir de
        um dicionário.
        """

        return cls(
            id=data[
                "id"
            ],
            name=data[
                "name"
            ],
            category=data[
                "category"
            ],
            subcategory=data.get(
                "subcategory",
                "",
            ),
            manufacturer=data.get(
                "manufacturer",
                "",
            ),
            model=data.get(
                "model",
                "",
            ),
            summary=data.get(
                "summary",
                "",
            ),
            tags=data.get(
                "tags",
                [],
            ),
            keywords=data.get(
                "keywords",
                [],
            ),
            aliases=data.get(
                "aliases",
                [],
            ),
            related=data.get(
                "related",
                [],
            ),
            references=data.get(
                "references",
                [],
            ),
            metadata=data.get(
                "metadata",
                {},
            ),
            version=data.get(
                "version",
                "1.0",
            ),
            priority=data.get(
                "priority",
                0,
            ),
        )

