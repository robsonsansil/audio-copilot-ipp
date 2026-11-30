"""
Audio Copilot IPP

Página de Perfis.
"""

from frontend.pages.crud_page import CrudPage


class ProfilesPage(CrudPage):
    """
    Página de gerenciamento de perfis.
    """

    TITLE = "Perfis"

    SUBTITLE = (
        "Gerencie os perfis cadastrados."
    )

    ENTITY_NAME = "Perfil"

    SEARCH_PLACEHOLDER = (
        "Pesquisar perfil..."
    )

    TABLE_COLUMNS = [
        "Nome",
        "Categoria",
    ]

    REPOSITORY_CLASS = None

    DIALOG_CLASS = None