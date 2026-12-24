"""
Layout principal da aplicação.
"""

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QStackedWidget,
)

from frontend.components.side_menu import SideMenu

from frontend.pages.home_page import HomePage
from frontend.pages.presets_page import PresetsPage
from frontend.pages.channels_page import ChannelsPage
from frontend.pages.projects_page import ProjectsPage
from frontend.pages.events_page import EventsPage
from frontend.pages.equipments_page import EquipmentsPage
from frontend.pages.mixer_page import MixerPage
from frontend.pages.monitor_page import MonitorPage
from frontend.pages.settings_page import SettingsPage

from frontend.navigation import navigation
from frontend.page_ids import PageId


class MainLayout(QWidget):
    """
    Layout principal da aplicação.
    """

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # --------------------------------------------------
        # Menu lateral
        # --------------------------------------------------

        self.side_menu = SideMenu()

        # --------------------------------------------------
        # Área das páginas
        # --------------------------------------------------

        self.pages = QStackedWidget()

        self.pages.addWidget(HomePage())          # HOME
        self.pages.addWidget(PresetsPage())       # PRESETS
        self.pages.addWidget(ChannelsPage())      # CHANNELS
        self.pages.addWidget(ProjectsPage())      # PROJECTS
        self.pages.addWidget(EventsPage())        # EVENTS
        self.pages.addWidget(EquipmentsPage())    # EQUIPMENTS
        self.pages.addWidget(MixerPage())         # MIXER
        self.pages.addWidget(MonitorPage())       # MONITOR
        self.pages.addWidget(SettingsPage())      # SETTINGS

        # --------------------------------------------------

        layout.addWidget(self.side_menu)
        layout.addWidget(self.pages)

        layout.setStretch(0, 0)
        layout.setStretch(1, 1)

        # --------------------------------------------------
        # Navegação
        # --------------------------------------------------

        self.side_menu.page_selected.connect(
            navigation.navigate
        )

        navigation.page_changed.connect(
            self.change_page
        )

    # ==================================================
    # Navegação
    # ==================================================

    def change_page(self, page: PageId):
        """
        Troca a página atual.
        """

        self.pages.setCurrentIndex(page)

        self.side_menu.update_selection(page)
