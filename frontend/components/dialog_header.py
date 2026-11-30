"""
Audio Copilot IPP

Cabeçalho padrão para os diálogos.
"""

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QFrame,
)


class DialogHeader(QWidget):
    """
    Cabeçalho reutilizável para os diálogos.

    Exibe:

    • Título
    • Subtítulo
    • Linha separadora
    """

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # ==================================================
        # Título
        # ==================================================

        self.title_label = QLabel()

        self.title_label.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
        """)

        layout.addWidget(self.title_label)

        # ==================================================
        # Subtítulo
        # ==================================================

        self.subtitle_label = QLabel()

        self.subtitle_label.setWordWrap(True)

        self.subtitle_label.setStyleSheet("""
            color:gray;
        """)

        layout.addWidget(self.subtitle_label)

        # ==================================================
        # Separador
        # ==================================================

        line = QFrame()

        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)

        layout.addWidget(line)

    # ==================================================
    # Interface pública
    # ==================================================

    def set_title(self, title: str):
        """
        Define o título do diálogo.
        """

        self.title_label.setText(title)

    # --------------------------------------------------

    def set_subtitle(self, subtitle: str):
        """
        Define o subtítulo do diálogo.
        """

        self.subtitle_label.setText(subtitle)