"""
Audio Copilot IPP

Página de gerenciamento de Equipamentos.
"""

from database.repositories.equipment_repository import (
    EquipmentRepository,
)

from frontend.dialogs.equipment_dialog import (
    EquipmentDialog,
)

from frontend.pages.crud_page import (
    CrudPage,
)


class EquipmentsPage(CrudPage):
    """
    Página de gerenciamento de Equipamentos.
    """

    TITLE = "Equipamentos"

    SUBTITLE = (
        "Gerenciamento dos equipamentos cadastrados na Biblioteca Inteligente."
    )

    ENTITY_NAME = "Equipamento"

    SEARCH_PLACEHOLDER = (
        "Pesquisar equipamentos..."
    )

    TABLE_COLUMNS = [
        "★",
        "Nome",
        "Categoria",
        "Fabricante",
        "Modelo",
        "Local",
        "Ativo",
    ]

    REPOSITORY_CLASS = (
        EquipmentRepository
    )

    DIALOG_CLASS = (
        EquipmentDialog
    )