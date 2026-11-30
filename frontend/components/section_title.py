"""
Audio Copilot IPP

Componente reutilizável para títulos de seções.
"""

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QFrame,
)


class SectionTitle(QWidget):
    """
    Componente padronizado para títulos internos
    da interface.
    """

    def __init__(
        self,
        title: str,
        subtitle: str = "",
    ):
        super().__init__()

        layout = QVBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 18)
        layout.setSpacing(6)

        # ==================================================
        # Título
        # ==================================================

        self.title_label = QLabel(title)

        self.title_label.setStyleSheet("""
            QLabel{
                font-size:20px;
                font-weight:700;
                color:white;
            }
        """)

        layout.addWidget(self.title_label)

        # ==================================================
        # Subtítulo
        # ==================================================

        self.subtitle_label = QLabel(subtitle)

        self.subtitle_label.setWordWrap(True)

        self.subtitle_label.setStyleSheet("""
            QLabel{
                color:#9A9A9A;
                font-size:13px;
            }
        """)

        if subtitle.strip():
            layout.addWidget(self.subtitle_label)

        # ==================================================
        # Separador
        # ==================================================

        self.line = QFrame()

        self.line.setFrameShape(
            QFrame.Shape.HLine
        )

        self.line.setFrameShadow(
            QFrame.Shadow.Plain
        )

        self.line.setStyleSheet("""
            color:#444444;
        """)

        layout.addWidget(self.line)