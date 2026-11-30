"""
Audio Copilot IPP

Componente visual para exibição de tags.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QSizePolicy,
)


class TagChip(QLabel):
    """
    Exibe uma tag em formato de chip.

    Utilizado na Biblioteca Inteligente para
    representar categorias e palavras-chave.
    """

    def __init__(
        self,
        text: str,
    ):
        super().__init__(text)

        self.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.setSizePolicy(
            QSizePolicy.Policy.Fixed,
            QSizePolicy.Policy.Fixed,
        )

        self.setContentsMargins(
            10,
            4,
            10,
            4,
        )

        self.setStyleSheet("""
            QLabel{
                background:#E8EEF9;
                color:#2D6CDF;
                border:1px solid #BFD3FF;
                border-radius:10px;
                padding:4px 10px;
                font-size:12px;
                font-weight:600;
            }
        """)

    # ==================================================
    # API Pública
    # ==================================================

    def set_text(
        self,
        text: str,
    ):
        """
        Atualiza o texto da tag.
        """

        self.setText(text)

    # --------------------------------------------------

    def text_value(
        self,
    ) -> str:
        """
        Retorna o texto da tag.
        """

        return self.text()