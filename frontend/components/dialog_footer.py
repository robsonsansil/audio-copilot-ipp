"""
Audio Copilot IPP

Rodapé padrão para os diálogos.
"""

from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QFrame,
)


class DialogFooter(QWidget):
    """
    Rodapé reutilizável dos diálogos.

    Exibe:

    • Linha separadora
    • Botão Cancelar
    • Botão Salvar
    """

    cancel_clicked = Signal()
    save_clicked = Signal()

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        layout.setSpacing(12)

        # ==================================================
        # Separador
        # ==================================================

        self.separator = QFrame()

        self.separator.setFrameShape(
            QFrame.Shape.HLine
        )

        self.separator.setFrameShadow(
            QFrame.Shadow.Sunken
        )

        # ==================================================
        # Botões
        # ==================================================

        self.cancel_button = QPushButton(
            "Cancelar"
        )

        self.save_button = QPushButton(
            "Salvar"
        )

        self.save_button.setDefault(True)

        # ==================================================
        # Layout principal
        # ==================================================

        container = QVBoxLayout()

        container.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        container.setSpacing(14)

        container.addWidget(
            self.separator
        )

        buttons = QHBoxLayout()

        buttons.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        buttons.addStretch()

        buttons.addWidget(
            self.cancel_button
        )

        buttons.addWidget(
            self.save_button
        )

        container.addLayout(buttons)

        layout.addLayout(container)

        # ==================================================
        # Eventos
        # ==================================================

        self.cancel_button.clicked.connect(
            self.cancel_clicked.emit
        )

        self.save_button.clicked.connect(
            self.save_clicked.emit
        )

    # ==================================================
    # Interface pública
    # ==================================================

    def set_save_text(
        self,
        text: str,
    ):
        """
        Altera o texto do botão Salvar.
        """

        self.save_button.setText(text)

    # --------------------------------------------------

    def set_cancel_text(
        self,
        text: str,
    ):
        """
        Altera o texto do botão Cancelar.
        """

        self.cancel_button.setText(text)

    # --------------------------------------------------

    def enable_save(
        self,
        enabled: bool,
    ):
        """
        Habilita ou desabilita o botão Salvar.
        """

        self.save_button.setEnabled(enabled)

    # --------------------------------------------------

    def enable_cancel(
        self,
        enabled: bool,
    ):
        """
        Habilita ou desabilita o botão Cancelar.
        """

        self.cancel_button.setEnabled(enabled)