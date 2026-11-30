"""
Audio Copilot IPP

Página de gerenciamento de Eventos.
"""

from database.repositories.event_repository import (
    EventRepository,
)

from frontend.dialogs.event_dialog import (
    EventDialog,
)

from frontend.pages.crud_page import (
    CrudPage,
)


class EventsPage(CrudPage):
    """
    Página de gerenciamento de Eventos.
    """

    TITLE = "Eventos"

    SUBTITLE = (
        "Gerenciamento dos eventos do Audio Copilot IPP."
    )

    ENTITY_NAME = "Evento"

    SEARCH_PLACEHOLDER = (
        "Pesquisar eventos..."
    )

    TABLE_COLUMNS = [
        "★",
        "Nome",
        "Data",
        "Hora",
        "Local",
        "Operador",
        "Status",
    ]

    REPOSITORY_CLASS = (
        EventRepository
    )

    DIALOG_CLASS = (
        EventDialog
    )