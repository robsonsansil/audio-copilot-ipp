"""
Janela principal do Audio Copilot IPP.
"""

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
)

from frontend.components.top_bar import TopBar
from frontend.components.status_bar import StatusBar
from frontend.layouts.main_layout import MainLayout


class MainWindow(QMainWindow):
    """Janela principal."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Audio Copilot IPP")

        # Abre maximizada
        self.showMaximized()

        # Widget central
        central = QWidget()
        self.setCentralWidget(central)

        # Layout principal
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Componentes
        self.top_bar = TopBar()
        self.main_layout = MainLayout()
        self.status_bar = StatusBar()

        # Montagem da interface
        layout.addWidget(self.top_bar)
        layout.addWidget(self.main_layout)
        layout.addWidget(self.status_bar)

        # A área central ocupa todo o espaço disponível
        layout.setStretch(0, 0)  # TopBar
        layout.setStretch(1, 1)  # Área principal
        layout.setStretch(2, 0)  # StatusBar