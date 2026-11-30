"""
Audio Copilot IPP

Página de gerenciamento de Projetos.
"""

from database.repositories.project_repository import (
    ProjectRepository,
)

from frontend.dialogs.project_dialog import (
    ProjectDialog,
)

from frontend.pages.crud_page import (
    CrudPage,
)


class ProjectsPage(CrudPage):
    """
    Página de gerenciamento de Projetos.
    """

    TITLE = "Projetos"

    SUBTITLE = (
        "Gerenciamento dos projetos permanentes do Audio Copilot IPP."
    )

    ENTITY_NAME = "Projeto"

    SEARCH_PLACEHOLDER = (
        "Pesquisar projetos..."
    )

    TABLE_COLUMNS = [
        "★",
        "Nome",
        "Categoria",
        "Local",
        "Responsável",
        "Ativo",
    ]

    REPOSITORY_CLASS = (
        ProjectRepository
    )

    DIALOG_CLASS = (
        ProjectDialog
    )