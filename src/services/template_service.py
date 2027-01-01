"""
Audio Copilot 
Template Service
"""

from __future__ import annotations

from enums.template_category import TemplateCategory
from models.template import Template
from repositories.template_repository import TemplateRepository


class TemplateService:
    """
    Camada de serviço responsável pelas regras de negócio
    relacionadas aos templates.
    """

    def __init__(
        self,
        repository: TemplateRepository | None = None,
    ):
        self.repository = repository or TemplateRepository()

    # ------------------------------------------------------------------
    # Consulta
    # ------------------------------------------------------------------

    def get_all(self) -> list[Template]:
        """
        Retorna todos os templates.
        """
        return self.repository.load_all()

    def get_by_id(self, template_id: str) -> Template | None:
        """
        Retorna um template pelo ID.
        """
        return self.repository.find_by_id(template_id)

    def get_by_category(
        self,
        category: TemplateCategory,
    ) -> list[Template]:
        """
        Retorna todos os templates de uma categoria.
        """
        return self.repository.find_by_category(category)

    # ------------------------------------------------------------------
    # Pesquisa
    # ------------------------------------------------------------------

    def search(self, text: str) -> list[Template]:
        """
        Pesquisa templates por nome, descrição ou tags.
        """

        text = text.strip().lower()

        if not text:
            return self.get_all()

        result: list[Template] = []

        for template in self.get_all():

            if text in template.name.lower():
                result.append(template)
                continue

            if text in template.description.lower():
                result.append(template)
                continue

            if any(text in tag.lower() for tag in template.tags):
                result.append(template)

        return result

    # ------------------------------------------------------------------
    # Favoritos
    # ------------------------------------------------------------------

    def get_favorites(self) -> list[Template]:
        """
        Retorna apenas os templates favoritos.
        """

        return [
            template
            for template in self.get_all()
            if template.favorite
        ]

    # ------------------------------------------------------------------
    # Ordenação
    # ------------------------------------------------------------------

    def sort_by_name(
        self,
        templates: list[Template],
    ) -> list[Template]:
        """
        Ordena pelo nome.
        """

        return sorted(
            templates,
            key=lambda template: template.name.lower(),
        )

    def sort_by_category(
        self,
        templates: list[Template],
    ) -> list[Template]:
        """
        Ordena pela categoria.
        """

        return sorted(
            templates,
            key=lambda template: (
                template.category.value,
                template.name.lower(),
            ),
        )

    # ------------------------------------------------------------------
    # Validação
    # ------------------------------------------------------------------

    def validate(self, template: Template) -> bool:
        """
        Valida um template.
        """

        if not template.id:
            return False

        if not template.name:
            return False

        if not template.category:
            return False

        if template.manifest_path is None:
            return False

        if not template.manifest_path.exists():
            return False

        if template.content_path is None:
            return False

        if not template.content_path.exists():
            return False

        return True

    # ------------------------------------------------------------------
    # Criação
    # ------------------------------------------------------------------

    def create_project(self, template: Template) -> dict:
        """
        Cria um projeto a partir do template.

        Nesta primeira versão apenas retorna
        o conteúdo do template.
        """

        if not self.validate(template):
            raise ValueError(
                "Template inválido."
            )

        return template.content.copy()

    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------

    def exists(self, template_id: str) -> bool:
        """
        Verifica se um template existe.
        """

        return self.get_by_id(template_id) is not None

    def count(self) -> int:
        """
        Retorna a quantidade de templates.
        """

        return len(self.get_all())


