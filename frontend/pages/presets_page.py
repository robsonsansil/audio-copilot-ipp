"""
Audio Copilot IPP

Página de gerenciamento de Presets.
"""

from database.repositories.preset_repository import (
    PresetRepository,
)

from frontend.dialogs.preset_dialog import (
    PresetDialog,
)

from frontend.pages.crud_page import (
    CrudPage,
)


class PresetsPage(CrudPage):
    """
    Página de gerenciamento de Presets.
    """

    TITLE = "Presets"

    SUBTITLE = (
        "Biblioteca inteligente de presets do sistema."
    )

    ENTITY_NAME = "Preset"

    SEARCH_PLACEHOLDER = (
        "Pesquisar presets..."
    )

    TABLE_COLUMNS = [
        "★",
        "Nome",
        "Categoria",
        "Tipo",
    ]

    REPOSITORY_CLASS = (
        PresetRepository
    )

    DIALOG_CLASS = (
        PresetDialog
    )