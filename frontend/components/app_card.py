"""
Audio Copilot IPP

Componente padrão de Card da aplicação.
"""

from PySide6.QtCore import Qt, Signal

from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
)


class AppCard(QFrame):
    """
    Card reutilizável da aplicação.
    """

    clicked = Signal()

    def __init__(
        self,
        title: str,
        text: str = ""
    ):
        super().__init__()

        self.setObjectName("AppCard")

        self.setCursor(Qt.PointingHandCursor)

        self.setStyleSheet("""
            QFrame#AppCard{
                background-color:#2B2B2B;
                border:1px solid #3B3B3B;
                border-radius:8px;
            }

            QFrame#AppCard:hover{
                border:1px solid #3E7BFA;
                background:#323232;
            }

            QLabel#Title{
                font-size:15px;
                font-weight:bold;
            }

            QLabel#Text{
                color:#BBBBBB;
                font-size:12px;
            }
        """)

        layout = QVBoxLayout(self)

        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(8)

        title_label = QLabel(title)
        title_label.setObjectName("Title")

        text_label = QLabel(text)
        text_label.setObjectName("Text")
        text_label.setWordWrap(True)

        layout.addWidget(title_label)
        layout.addWidget(text_label)

    def mousePressEvent(self, event):
        """
        Dispara o sinal quando o card é clicado.
        """

        if event.button() == Qt.LeftButton:
            self.clicked.emit()

        super().mousePressEvent(event)