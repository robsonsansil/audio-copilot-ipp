"""
Audio Copilot IPP

Barra de status da aplicação.
"""

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel
)

from PySide6.QtCore import Qt


class StatusBar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout()

        layout.setContentsMargins(10, 6, 10, 6)
        layout.setSpacing(10)

        # Lado esquerdo
        self.system_status = QLabel("Sistema pronto")

        # Centro
        self.message = QLabel("Aguardando comandos...")
        self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Lado direito
        self.connection_status = QLabel("Ui24R: Offline")
        self.connection_status.setAlignment(Qt.AlignmentFlag.AlignRight)

        layout.addWidget(self.system_status)
        layout.addStretch()
        layout.addWidget(self.message)
        layout.addStretch()
        layout.addWidget(self.connection_status)

        self.setLayout(layout)