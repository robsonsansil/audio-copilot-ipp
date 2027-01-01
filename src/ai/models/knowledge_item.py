"""
==========================================================
Audio Copilot 

knowledge_item.py

Modelo da Base de Conhecimento.

Representa um item de conhecimento utilizado pela IA
para responder dúvidas sobre áudio profissional.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class KnowledgeItem:
    """
    Representa um item da Base de Conhecimento.

    Cada item é armazenado em um arquivo JSON e pode
    conter explicações, listas, referências e
    relacionamentos com outros conceitos.

    Esta classe representa exatamente o formato oficial
    utilizado pela Base de Conhecimento do
    Audio Copilot .
    """

    id: str
    title: str
    category: str

    summary: str

    content: list[dict] = field(default_factory=list)

    tags: list[str] = field(default_factory=list)

    keywords: list[str] = field(default_factory=list)

    aliases: list[str] = field(default_factory=list)

    related: list[str] = field(default_factory=list)

    references: list[str] = field(default_factory=list)

    version: str = "1.0"

    priority: int = 0

    # ======================================================
    # Pesquisa
    # ======================================================

    def matches(self, text: str) -> bool:
        """
        Verifica se existe correspondência direta.

        A comparação considera:

        - título
        - aliases
        - keywords
        """

        value = text.lower().strip()

        if self.title.lower() == value:
            return True

        if value in (alias.lower() for alias in self.aliases):
            return True

        if value in (keyword.lower() for keyword in self.keywords):
            return True

        return False

    def contains(self, text: str) -> bool:
        """
        Pesquisa textual parcial.

        A busca considera:

        - título
        - resumo
        - conteúdo
        - aliases
        - keywords
        - tags
        """

        value = text.lower()

        if value in self.search_text:
            return True

        return False

    @property
    def search_text(self) -> str:
        """
        Consolida todo o conteúdo pesquisável
        em uma única string.
        """

        fields = [
            self.title,
            self.summary,
            *self.aliases,
            *self.keywords,
            *self.tags,
        ]

        for section in self.content:

            title = section.get("title", "")
            text = section.get("text", "")

            fields.append(title)
            fields.append(text)

            for item in section.get("items", []):
                fields.append(item)

        return " ".join(fields).lower()

    # ======================================================
    # Serialização
    # ======================================================

    def to_dict(self) -> dict:
        """
        Converte o objeto para dicionário.
        """

        return {
            "id": self.id,
            "title": self.title,
            "category": self.category,
            "summary": self.summary,
            "content": self.content,
            "tags": self.tags,
            "keywords": self.keywords,
            "aliases": self.aliases,
            "related": self.related,
            "references": self.references,
            "version": self.version,
            "priority": self.priority,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "KnowledgeItem":
        """
        Cria um KnowledgeItem a partir de um dicionário.
        """

        return cls(
            id=data["id"],
            title=data["title"],
            category=data["category"],
            summary=data.get("summary", ""),
            content=data.get("content", []),
            tags=data.get("tags", []),
            keywords=data.get("keywords", []),
            aliases=data.get("aliases", []),
            related=data.get("related", []),
            references=data.get("references", []),
            version=data.get("version", "1.0"),
            priority=data.get("priority", 0),
        )


