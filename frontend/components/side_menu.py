"""
Audio Copilot IPP

Menu lateral da aplicação.
"""

from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QSizePolicy,
)

from frontend.page_ids import PageId


class SideMenu(QWidget):
    """Menu lateral."""

    page_selected = Signal(PageId)

    def __init__(self):
        super().__init__()

        self.setFixedWidth(220)

        self.buttons = {}

        layout = QVBoxLayout(self)

        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        menu = [
            (PageId.HOME, "🏠 Home"),
            (PageId.PRESETS, "🎛 Presets"),
            (PageId.CHANNELS, "🎤 Canais"),
            (PageId.PROJECTS, "📁 Projetos"),
            (PageId.EVENTS, "📅 Eventos"),
            (PageId.EQUIPMENTS, "🎙 Equipamentos"),
            (PageId.MIXER, "🎚 Mixer"),
            (PageId.MONITOR, "📈 Monitor"),
            (PageId.SETTINGS, "⚙ Configurações"),
        ]

        for page_id, text in menu:

            button = QPushButton(text)

            button.setMinimumHeight(42)

            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed
            )

            button.clicked.connect(
                lambda checked=False, pid=page_id: self.page_selected.emit(pid)
            )

            layout.addWidget(button)

            self.buttons[page_id] = button

        layout.addStretch()

        self.update_selection(PageId.HOME)

    def update_selection(self, current_page: PageId):
        """Atualiza o botão selecionado."""

        normal_style = ""

        selected_style = """
            QPushButton{
                background-color:#2D6CDF;
                color:white;
                font-weight:bold;
            }
        """

        for page_id, button in self.buttons.items():

            if page_id == current_page:
                button.setStyleSheet(selected_style)
            else:
                button.setStyleSheet(normal_style)