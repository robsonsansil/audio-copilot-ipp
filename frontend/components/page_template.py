"""
Audio Copilot IPP

Template padrão para todas as páginas da aplicação.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QFrame,
)

from frontend.components.page_toolbar import PageToolbar


class PageTemplate(QWidget):
    """Template base para todas as páginas."""

    def __init__(
        self,
        title: str,
        subtitle: str,
        show_toolbar: bool = True
    ):
        super().__init__()

        layout = QVBoxLayout(self)

        layout.setContentsMargins(40, 35, 40, 35)
        layout.setSpacing(20)

        # ==================================================
        # Cabeçalho
        # ==================================================

        title_label = QLabel(title)
        title_label.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
        """)

        subtitle_label = QLabel(subtitle)
        subtitle_label.setStyleSheet("""
            color: gray;
            font-size: 14px;
        """)

        layout.addWidget(title_label)
        layout.addWidget(subtitle_label)

        # ==================================================
        # Toolbar (Opcional)
        # ==================================================

        self.toolbar = None

        if show_toolbar:
            self.toolbar = PageToolbar()
            layout.addWidget(self.toolbar)

        # ==================================================
        # Separador
        # ==================================================

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)

        layout.addWidget(line)

        # ==================================================
        # Conteúdo
        # ==================================================

        self.content = QWidget()

        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(15)
        self.content_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        layout.addWidget(self.content, 1)

    # ==================================================
    # Métodos auxiliares
    # ==================================================

    def add_content_widget(self, widget):
        """
        Adiciona um widget à área de conteúdo da página.
        """

        self.content_layout.addWidget(widget)