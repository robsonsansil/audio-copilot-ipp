"""
Audio Copilot IPP

Barra de ferramentas padrão das páginas.
"""

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton,
)


class PageToolbar(QWidget):
    """Barra de ferramentas reutilizável."""

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # ==================================================
        # Botões
        # ==================================================

        self.btn_new = QPushButton("➕ Novo")
        self.btn_edit = QPushButton("✏ Editar")
        self.btn_duplicate = QPushButton("📄 Duplicar")
        self.btn_delete = QPushButton("🗑 Excluir")
        self.btn_refresh = QPushButton("🔄 Atualizar")

        buttons = [
            self.btn_new,
            self.btn_edit,
            self.btn_duplicate,
            self.btn_delete,
            self.btn_refresh,
        ]

        for button in buttons:

            button.setMinimumHeight(36)

            layout.addWidget(button)

        layout.addStretch()