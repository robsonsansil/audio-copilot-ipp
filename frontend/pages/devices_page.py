"""
Audio Copilot IPP

Página de Dispositivos.
"""

from frontend.pages.crud_page import CrudPage


class DevicesPage(CrudPage):
    """
    Página de gerenciamento de dispositivos.
    """

    TITLE = "Dispositivos"

    SUBTITLE = (
        "Gerencie os dispositivos cadastrados."
    )

    ENTITY_NAME = "Dispositivo"

    SEARCH_PLACEHOLDER = (
        "Pesquisar dispositivo..."
    )

    TABLE_COLUMNS = [
        "Nome",
        "Tipo",
        "IP",
    ]

    REPOSITORY_CLASS = None

    DIALOG_CLASS = None