"""
Audio Copilot IPP

Switch reutilizável para formulários.
"""

from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QCheckBox,
)


class FormSwitch(QWidget):
    """
    Campo booleano reutilizável.

    Exemplo:

        [✓] Ativo

        [ ] Favorito

        [✓] Compartilhado
    """

    changed = Signal(bool)

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(
        self,
        text: str,
        checked: bool = False,
    ):
        super().__init__()

        self.checkbox = QCheckBox()

        self.label = QLabel(text)

        self.build_ui()

        self.set_checked(checked)

        self.checkbox.toggled.connect(
            self.changed.emit
        )

    # ==================================================
    # Interface
    # ==================================================

    def build_ui(self):
        """
        Monta a interface.
        """

        layout = QHBoxLayout(self)

        layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        layout.setSpacing(8)

        layout.addWidget(self.checkbox)

        layout.addWidget(self.label)

        layout.addStretch()

    # ==================================================
    # Interface pública
    # ==================================================

    def is_checked(self) -> bool:
        """
        Retorna o estado atual.
        """

        return self.checkbox.isChecked()

    # --------------------------------------------------

    def set_checked(
        self,
        checked: bool,
    ):
        """
        Define o estado.
        """

        self.checkbox.setChecked(checked)

    # --------------------------------------------------

    def set_text(
        self,
        text: str,
    ):
        """
        Altera o texto.
        """

        self.label.setText(text)

    # --------------------------------------------------

    def text(self) -> str:
        """
        Retorna o texto.
        """

        return self.label.text()

    # --------------------------------------------------

    def set_enabled(
        self,
        enabled: bool,
    ):
        """
        Habilita ou desabilita o componente.
        """

        self.checkbox.setEnabled(enabled)
        self.label.setEnabled(enabled)

    # --------------------------------------------------

    def toggle(self):
        """
        Inverte o estado.
        """

        self.checkbox.toggle()

    # --------------------------------------------------

    def set_focus(self):
        """
        Define foco no componente.
        """

        self.checkbox.setFocus()