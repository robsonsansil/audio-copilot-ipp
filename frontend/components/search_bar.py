"""
Audio Copilot IPP

Barra de pesquisa reutilizável.
"""

from PySide6.QtCore import Qt, Signal

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
)


class SearchBar(QWidget):
    """
    Barra de pesquisa padrão utilizada pelos CRUDs.
    """

    search_changed = Signal(str)

    search_requested = Signal(str)

    def __init__(
        self,
        placeholder="Pesquisar...",
    ):
        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # ==================================================
        # Campo de pesquisa
        # ==================================================

        self.search_edit = QLineEdit()

        self.search_edit.setPlaceholderText(
            placeholder
        )

        self.search_edit.setClearButtonEnabled(
            True
        )

        self.search_edit.setMinimumHeight(36)

        self.search_edit.returnPressed.connect(
            self.__return_pressed
        )

        # ==================================================
        # Botão limpar
        # ==================================================

        self.btn_clear = QPushButton("Limpar")

        self.btn_clear.setMinimumHeight(36)

        self.btn_clear.setFixedWidth(90)

        # ==================================================
        # Layout
        # ==================================================

        layout.addWidget(
            self.search_edit,
            1,
        )

        layout.addWidget(
            self.btn_clear,
        )

        # ==================================================
        # Eventos
        # ==================================================

        self.search_edit.textChanged.connect(
            self.search_changed.emit
        )

        self.btn_clear.clicked.connect(
            self.clear
        )

        # ==================================================
        # Aparência
        # ==================================================

        self.search_edit.setStyleSheet("""
            QLineEdit{
                padding-left:10px;
                padding-right:10px;
            }
        """)

    # ==================================================
    # Eventos internos
    # ==================================================

    def __return_pressed(self):
        """
        Disparado ao pressionar Enter.
        """

        self.search_requested.emit(
            self.text()
        )

    # ==================================================
    # Métodos públicos
    # ==================================================

    def text(self):
        """
        Retorna o texto digitado.
        """

        return self.search_edit.text()

    # --------------------------------------------------

    @property
    def value(self):
        """
        Alias para text().
        """

        return self.text()

    # --------------------------------------------------

    def set_text(
        self,
        text,
    ):
        """
        Define o texto da pesquisa.
        """

        self.search_edit.setText(text)

    # --------------------------------------------------

    def clear(self):
        """
        Limpa a pesquisa.
        """

        self.search_edit.clear()

        self.search_edit.setFocus()

    # --------------------------------------------------

    def set_focus(self):
        """
        Coloca o foco no campo.
        """

        self.search_edit.setFocus(
            Qt.FocusReason.OtherFocusReason
        )

    # --------------------------------------------------

    def select_all(self):
        """
        Seleciona todo o texto.
        """

        self.search_edit.selectAll()

    # --------------------------------------------------

    def is_empty(self):
        """
        Indica se a pesquisa está vazia.
        """

        return self.text().strip() == ""

    # --------------------------------------------------

    def set_placeholder(
        self,
        text,
    ):
        """
        Altera o placeholder.
        """

        self.search_edit.setPlaceholderText(
            text
        )