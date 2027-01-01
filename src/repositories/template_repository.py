"""
Audio Copilot 
Template Repository
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from enums.template_category import TemplateCategory
from models.template import Template


class TemplateRepository:
    """
    Repositório responsável por localizar e carregar
    os templates existentes em resources/templates.
    """

    def __init__(self, templates_path: Path | None = None):

        if templates_path is None:
            self.templates_path = (
                Path(__file__)
                .resolve()
                .parents[2]
                / "resources"
                / "templates"
            )
        else:
            self.templates_path = Path(templates_path)

    # ------------------------------------------------------------------
    # Métodos Públicos
    # ------------------------------------------------------------------

    def load_all(self) -> list[Template]:
        """
        Carrega todos os templates encontrados.
        """

        templates: list[Template] = []

        for category in TemplateCategory:

            category_path = self.templates_path / f"{category.value}s"

            if not category_path.exists():
                continue

            for template_folder in sorted(category_path.iterdir()):

                if not template_folder.is_dir():
                    continue

                template = self.load(template_folder)

                if template is not None:
                    templates.append(template)

        return templates

    def load(self, folder: Path) -> Template | None:
        """
        Carrega um template.
        """

        manifest_path = folder / "manifest.json"
        content_path = folder / "content.json"
        readme_path = folder / "README.md"
        thumbnail_path = folder / "thumbnail.png"

        if not manifest_path.exists():
            return None

        with open(manifest_path, "r", encoding="utf-8") as file:
            manifest = json.load(file)

        content = {}

        if content_path.exists():
            with open(content_path, "r", encoding="utf-8") as file:
                content = json.load(file)

        created_at = self._parse_datetime(
            manifest.get("created_at")
        )

        updated_at = self._parse_datetime(
            manifest.get("updated_at")
        )

        return Template(
            id=manifest["id"],
            name=manifest["name"],
            description=manifest.get("description", ""),
            category=TemplateCategory.from_string(
                manifest["category"]
            ),
            version=manifest.get("version", "1.0.0"),
            author=manifest.get("author", ""),
            company=manifest.get("company", ""),
            system=manifest.get("system", False),
            favorite=manifest.get("favorite", False),
            tags=manifest.get("tags", []),
            manifest_path=manifest_path,
            content_path=content_path,
            thumbnail_path=thumbnail_path,
            readme_path=readme_path,
            content=content,
            created_at=created_at,
            updated_at=updated_at,
            min_app_version=manifest.get(
                "min_app_version",
                "1.0.0",
            ),
        )

    def find_by_id(self, template_id: str) -> Template | None:
        """
        Procura um template pelo ID.
        """

        for template in self.load_all():

            if template.id == template_id:
                return template

        return None

    def find_by_category(
        self,
        category: TemplateCategory,
    ) -> list[Template]:
        """
        Retorna todos os templates de uma categoria.
        """

        return [
            template
            for template in self.load_all()
            if template.category == category
        ]

    # ------------------------------------------------------------------
    # Métodos Privados
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_datetime(
        value: str | None,
    ) -> datetime | None:

        if not value:
            return None

        try:
            return datetime.fromisoformat(value)
        except ValueError:
            return None


