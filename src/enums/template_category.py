"""
Audio Copilot 
Template Category Enum

Define as categorias oficiais de templates do sistema.
"""

from enum import Enum


class TemplateCategory(str, Enum):
    """Categorias oficiais de templates."""

    PROJECT = "project"
    EVENT = "event"
    LIBRARY = "library"
    PROFILE = "profile"
    PRESET = "preset"
    SYSTEM = "system"

    @classmethod
    def values(cls) -> list[str]:
        """Retorna todas as categorias em formato texto."""
        return [item.value for item in cls]

    @classmethod
    def from_string(cls, value: str) -> "TemplateCategory":
        """
        Converte uma string para TemplateCategory.

        Exemplo:
            TemplateCategory.from_string("project")
        """
        value = value.strip().lower()

        for category in cls:
            if category.value == value:
                return category

        raise ValueError(f"Categoria de template inválida: '{value}'")


