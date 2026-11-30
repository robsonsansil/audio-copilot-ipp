"""
Audio Copilot IPP

Componente reutilizável para páginas ainda não implementadas.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)

from frontend.components.section_title import SectionTitle


class Placeholder(QWidget):
    """
    Componente utilizado para indicar que um módulo
    ainda está em desenvolvimento.

    Também pode listar as funcionalidades previstas
    para a tela.
    """

    def __init__(
        self,
        text: str,
        title: str = "🚧 Módulo em desenvolvimento",
    ):
        super().__init__()

        layout = QVBoxLayout(self)

        layout.setContentsMargins(24, 32, 24, 24)
        layout.setSpacing(20)
        layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        # ==================================================
        # Título
        # ==================================================

        self.section = SectionTitle(
            title=title
        )

        layout.addWidget(self.section)

        # ==================================================
        # Texto
        # ==================================================

        self.label = QLabel(text)

        self.label.setWordWrap(True)

        self.label.setMaximumWidth(720)

        self.label.setAlignment(
            Qt.AlignmentFlag.AlignTop
            | Qt.AlignmentFlag.AlignLeft
        )

        self.label.setStyleSheet("""
            QLabel{
                color:#B8B8B8;
                font-size:15px;
                line-height:1.7em;
            }
        """)

        layout.addWidget(self.label)

        layout.addStretch()