"""
Audio Copilot IPP

Seção reutilizável para formulários.
"""

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)


class FormSection(QWidget):
    """
    Exibe uma seção de formulário composta por:

        Título
        Widget

    Exemplo:

    Nome
    [ QLineEdit ]

    Categoria
    [ QComboBox ]
    """

    def __init__(
        self,
        title: str,
        widget: QWidget,
        required: bool = False,
    ):
        super().__init__()

        self.title = title
        self.widget = widget
        self.required = required

        self.build_ui()

    # ==================================================
    # Interface
    # ==================================================

    def build_ui(self):
        """
        Monta a interface da seção.
        """

        layout = QVBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)

        layout.setSpacing(6)

        # ----------------------------------------------
        # Título
        # ----------------------------------------------

        self.label = QLabel()

        if self.required:
            self.label.setText(
                f"{self.title} *"
            )
        else:
            self.label.setText(
                self.title
            )

        self.label.setStyleSheet("""
            font-weight:600;
        """)

        layout.addWidget(self.label)

        # ----------------------------------------------
        # Campo
        # ----------------------------------------------

        layout.addWidget(self.widget)

    # ==================================================
    # Interface pública
    # ==================================================

    def set_title(self, title: str):
        """
        Altera o título.
        """

        self.title = title

        if self.required:
            self.label.setText(f"{title} *")
        else:
            self.label.setText(title)

    # --------------------------------------------------

    def set_required(
        self,
        required: bool,
    ):
        """
        Define se o campo é obrigatório.
        """

        self.required = required

        self.set_title(self.title)

    # --------------------------------------------------

    def get_widget(self):
        """
        Retorna o widget associado.
        """

        return self.widget