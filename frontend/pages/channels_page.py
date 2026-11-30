"""
Audio Copilot IPP

Página de gerenciamento dos canais.
"""

from database.repositories.channel_repository import (
    ChannelRepository,
)

from frontend.dialogs.channel_dialog import (
    ChannelDialog,
)

from frontend.pages.crud_page import CrudPage


class ChannelsPage(CrudPage):
    """
    Página responsável pelo gerenciamento
    dos canais de áudio.
    """

    TITLE = "Canais"

    SUBTITLE = (
        "Gerencie todos os canais "
        "utilizados nos projetos."
    )

    ENTITY_NAME = "Canal"

    SEARCH_PLACEHOLDER = (
        "Pesquisar canal..."
    )

    TABLE_COLUMNS = [
        "Canal",
        "Nome",
        "Cor",
        "Grupo",
        "Entrada",
        "Perfil",
        "Equipamento",
    ]

    REPOSITORY_CLASS = (
        ChannelRepository
    )

    DIALOG_CLASS = (
        ChannelDialog
    )

    # ==========================================
    # Pesquisa
    # ==========================================

    def build_search_text(
        self,
        channel,
    ):
        """
        Texto utilizado pela pesquisa.
        """

        return " ".join([
            str(channel.number),
            channel.name,
            channel.color,
            channel.group,
            channel.input_type,
            channel.profile_name,
            channel.device_name,
        ])