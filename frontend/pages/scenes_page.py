"""
Audio Copilot IPP

Página de Cenas.
"""

from frontend.pages.crud_page import CrudPage


class ScenesPage(CrudPage):
    """
    Página de gerenciamento de cenas.
    """

    TITLE = "Cenas"

    SUBTITLE = (
        "Gerencie as cenas cadastradas."
    )

    ENTITY_NAME = "Cena"

    SEARCH_PLACEHOLDER = (
        "Pesquisar cena..."
    )

    TABLE_COLUMNS = [
        "Nome",
        "Categoria",
    ]

    REPOSITORY_CLASS = None

    DIALOG_CLASS = None