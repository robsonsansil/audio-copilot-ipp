"""
Audio Copilot IPP

Classe base para todos os diálogos de entidades.
"""

from abc import abstractmethod

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QWidget,
)

from frontend.components.dialog_header import DialogHeader
from frontend.components.dialog_footer import DialogFooter


class BaseEntityDialog(QDialog):
    """
    Classe base para todos os diálogos do sistema.

    Responsabilidades:

    • Cabeçalho
    • Área do formulário
    • Rodapé
    • Fluxo padrão de salvar
    """

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(self, parent=None, entity=None):
        super().__init__(parent)

        self.entity = entity

        self.setMinimumWidth(700)

        self.build_ui()

        self.configure_dialog()

        if self.entity is not None:
            self.load_entity()

    # ==================================================
    # Interface
    # ==================================================

    def build_ui(self):
        """
        Monta a estrutura principal do diálogo.
        """

        layout = QVBoxLayout(self)

        layout.setContentsMargins(
            20,
            20,
            20,
            20,
        )

        layout.setSpacing(16)

        # ----------------------------------------------
        # Cabeçalho
        # ----------------------------------------------

        self.header = DialogHeader()

        layout.addWidget(self.header)

        # ----------------------------------------------
        # Área do formulário
        # ----------------------------------------------

        self.form_widget = QWidget()

        self.form_layout = QVBoxLayout(
            self.form_widget
        )

        self.form_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.form_layout.setSpacing(14)

        layout.addWidget(
            self.form_widget,
            1,
        )

        # ----------------------------------------------
        # Rodapé
        # ----------------------------------------------

        self.footer = DialogFooter()

        layout.addWidget(self.footer)

        # ----------------------------------------------
        # Eventos
        # ----------------------------------------------

        self.footer.save_clicked.connect(
            self.on_save
        )

        self.footer.cancel_clicked.connect(
            self.reject
        )

    # ==================================================
    # Métodos que devem ser implementados
    # ==================================================

    @abstractmethod
    def configure_dialog(self):
        """
        Configura:

        - título
        - subtítulo
        - formulário
        """
        raise NotImplementedError

    # --------------------------------------------------

    @abstractmethod
    def build_form(self):
        """
        Constrói os campos do formulário.
        """
        raise NotImplementedError

    # --------------------------------------------------

    @abstractmethod
    def load_entity(self):
        """
        Carrega os dados da entidade.
        """
        raise NotImplementedError

    # --------------------------------------------------

    @abstractmethod
    def get_entity(self):
        """
        Retorna a entidade preenchida.
        """
        raise NotImplementedError

    # ==================================================
    # Validação
    # ==================================================

    def validate(self):
        """
        Validação padrão.

        Pode ser sobrescrita.
        """

        return True

    # ==================================================
    # Eventos
    # ==================================================

    def on_save(self):
        """
        Fluxo padrão de gravação.
        """

        if not self.validate():
            return

        self.accept()

    # ==================================================
    # Métodos auxiliares
    # ==================================================

    def set_title(self, title):
        """
        Define o título do diálogo.
        """

        self.setWindowTitle(title)

        self.header.set_title(title)

    # --------------------------------------------------

    def set_subtitle(self, subtitle):
        """
       Define o subtítulo.
        """

        self.header.set_subtitle(subtitle)

    # --------------------------------------------------

    def add_widget(self, widget):
        """
        Adiciona um widget ao formulário.
        """

        self.form_layout.addWidget(widget)

    # --------------------------------------------------

    def add_spacing(self, value=10):
        """
        Adiciona espaçamento ao formulário.
        """

        self.form_layout.addSpacing(value)