"""
Audio Copilot IPP

Barra superior da aplicação.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
)


class TopBar(QWidget):
    """Barra superior da aplicação."""

    def __init__(self):
        super().__init__()

        self.setFixedHeight(70)

        self._build_ui()

    def _build_ui(self):

        # Layout principal
        layout = QHBoxLayout(self)

        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(15)

        # -------------------------
        # Área esquerda
        # -------------------------

        title_layout = QVBoxLayout()

        title = QLabel("Audio Copilot IPP")
        title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        subtitle = QLabel("Inteligência para Operação de Áudio")
        subtitle.setStyleSheet("""
            color:gray;
            font-size:11px;
        """)

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)

        layout.addLayout(title_layout)

        # Empurra o restante para a direita
        layout.addStretch()

        # -------------------------
        # Área direita
        # -------------------------

        version = QLabel("v0.0.1")

        version.setStyleSheet("""
            color:gray;
            font-size:12px;
        """)

        layout.addWidget(version, alignment=Qt.AlignRight)