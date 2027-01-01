"""
Audio Copilot 
Template Model
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from enums.template_category import TemplateCategory


@dataclass(slots=True)
class Template:
    """
    Representa um Template do Audio Copilot.

    Cada template corresponde a uma pasta contendo:

        manifest.json
        content.json
        README.md
        thumbnail.png
    """

    # ------------------------------------------------------------------
    # Identificação
    # ------------------------------------------------------------------

    id: str
    name: str
    description: str

    category: TemplateCategory

    version: str = "1.0.0"

    author: str = "Audio Copilot"

    company: str = ""

    # ------------------------------------------------------------------
    # Informações
    # ------------------------------------------------------------------

    system: bool = False

    favorite: bool = False

    tags: list[str] = field(default_factory=list)

    # ------------------------------------------------------------------
    # Arquivos
    # ------------------------------------------------------------------

    manifest_path: Path | None = None

    content_path: Path | None = None

    thumbnail_path: Path | None = None

    readme_path: Path | None = None

    # ------------------------------------------------------------------
    # Conteúdo
    # ------------------------------------------------------------------

    content: dict = field(default_factory=dict)

    # ------------------------------------------------------------------
    # Datas
    # ------------------------------------------------------------------

    created_at: datetime | None = None

    updated_at: datetime | None = None

    min_app_version: str = "1.0.0"

    # ------------------------------------------------------------------
    # Métodos auxiliares
    # ------------------------------------------------------------------

    @property
    def has_thumbnail(self) -> bool:
        """Retorna True se existir miniatura."""

        return (
            self.thumbnail_path is not None
            and self.thumbnail_path.exists()
        )

    @property
    def has_readme(self) -> bool:
        """Retorna True se existir README."""

        return (
            self.readme_path is not None
            and self.readme_path.exists()
        )

    @property
    def has_content(self) -> bool:
        """Retorna True se o template possui conteúdo."""

        return bool(self.content)

    @property
    def folder(self) -> Path | None:
        """Retorna a pasta do template."""

        if self.manifest_path is None:
            return None

        return self.manifest_path.parent

    def to_dict(self) -> dict:
        """Converte o objeto para dicionário."""

        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "category": self.category.value,
            "version": self.version,
            "author": self.author,
            "company": self.company,
            "system": self.system,
            "favorite": self.favorite,
            "tags": self.tags,
            "created_at": (
                self.created_at.isoformat()
                if self.created_at
                else None
            ),
            "updated_at": (
                self.updated_at.isoformat()
                if self.updated_at
                else None
            ),
            "min_app_version": self.min_app_version,
            "content": self.content,
        }

    def __str__(self) -> str:
        return f"{self.name} ({self.category.value})"

    def __repr__(self) -> str:
        return (
            f"Template("
            f"id='{self.id}', "
            f"name='{self.name}', "
            f"category='{self.category.value}')"
        )


