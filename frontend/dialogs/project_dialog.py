"""
Audio Copilot IPP

Diálogo de criação e edição de Projetos.
"""

from PySide6.QtWidgets import (
    QComboBox,
    QLineEdit,
    QMessageBox,
    QTextEdit,
)

from database.models.project import Project

from frontend.dialogs.base_entity_dialog import (
    BaseEntityDialog,
)

from frontend.components.form_section import (
    FormSection,
)

from frontend.components.form_switch import (
    FormSwitch,
)


class ProjectDialog(BaseEntityDialog):
    """
    Diálogo para criação e edição de Projetos.
    """

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(
        self,
        parent=None,
        entity: Project | None = None,
    ):
        super().__init__(
            parent=parent,
            entity=entity,
        )

    # ==================================================
    # Configuração
    # ==================================================

    def configure_dialog(self):
        """
        Configura o diálogo.
        """

        if self.entity is None:

            self.set_title(
                "Novo Projeto"
            )

            self.set_subtitle(
                "Cadastre um novo projeto para utilização nos eventos."
            )

        else:

            self.set_title(
                "Editar Projeto"
            )

            self.set_subtitle(
                "Edite as informações do projeto selecionado."
            )

        self.build_form()

    # ==================================================
    # Formulário
    # ==================================================

    def build_form(self):
        """
        Constrói o formulário.
        """

        # ----------------------------------------------
        # Nome
        # ----------------------------------------------

        self.name_edit = QLineEdit()

        self.name_edit.setPlaceholderText(
            "Ex.: Culto Domingo Manhã"
        )

        self.add_widget(

            FormSection(
                "Nome",
                self.name_edit,
                required=True,
            )

        )

        # ----------------------------------------------
        # Categoria
        # ----------------------------------------------

        self.category_combo = QComboBox()

        self.category_combo.setEditable(True)

        self.category_combo.addItems(

            [
                "Culto",
                "Estudo Bíblico",
                "Reunião de Oração",
                "Casamento",
                "Conferência",
                "Ensaio",
                "Evento Externo",
                "Congresso",
                "Workshop",
                "Outro",
            ]

        )

        self.add_widget(

            FormSection(
                "Categoria",
                self.category_combo,
            )

        )

        # ----------------------------------------------
        # Local
        # ----------------------------------------------

        self.location_edit = QLineEdit()

        self.location_edit.setPlaceholderText(
            "Ex.: Igreja Presbiteriana de Piracicaba"
        )

        self.add_widget(

            FormSection(
                "Local",
                self.location_edit,
            )

        )

        # ----------------------------------------------
        # Responsável
        # ----------------------------------------------

        self.responsible_edit = QLineEdit()

        self.responsible_edit.setPlaceholderText(
            "Ex.: Robson Sanches"
        )

        self.add_widget(

            FormSection(
                "Responsável",
                self.responsible_edit,
            )

        )

        # ----------------------------------------------
        # Observações
        # ----------------------------------------------

        self.notes_edit = QTextEdit()

        self.notes_edit.setMinimumHeight(
            120
        )

        self.add_widget(

            FormSection(
                "Observações",
                self.notes_edit,
            )

        )
        # ----------------------------------------------
        # Opções
        # ----------------------------------------------

        self.favorite_switch = FormSwitch(
            "Favorito"
        )

        self.active_switch = FormSwitch(
            "Projeto ativo",
            checked=True,
        )

        self.add_spacing()

        self.add_widget(
            self.favorite_switch
        )

        self.add_widget(
            self.active_switch
        )

        self.name_edit.setFocus()

    # ==================================================
    # Dados
    # ==================================================

    def load_entity(self):
        """
        Carrega os dados do projeto para o formulário.
        """

        self.name_edit.setText(
            self.entity.name
        )

        # ----------------------------------------------
        # Categoria
        # ----------------------------------------------

        index = self.category_combo.findText(
            self.entity.category
        )

        if index >= 0:

            self.category_combo.setCurrentIndex(
                index
            )

        else:

            self.category_combo.setEditText(
                self.entity.category
            )

        # ----------------------------------------------
        # Local
        # ----------------------------------------------

        self.location_edit.setText(
            self.entity.location
        )

        # ----------------------------------------------
        # Responsável
        # ----------------------------------------------

        self.responsible_edit.setText(
            self.entity.responsible
        )

        # ----------------------------------------------
        # Observações
        # ----------------------------------------------

        self.notes_edit.setPlainText(
            self.entity.notes
        )

        # ----------------------------------------------
        # Favorito
        # ----------------------------------------------

        self.favorite_switch.set_checked(
            getattr(
                self.entity,
                "favorite",
                False,
            )
        )

        # ----------------------------------------------
        # Ativo
        # ----------------------------------------------

        self.active_switch.set_checked(
            getattr(
                self.entity,
                "active",
                True,
            )
        )

    # ==================================================
    # Validação
    # ==================================================

    def validate(self):
        """
        Valida os dados do formulário.
        """

        name = self.name_edit.text().strip()

        if not name:

            QMessageBox.warning(
                self,
                "Campo obrigatório",
                "Informe o nome do projeto.",
            )

            self.name_edit.setFocus()

            return False

        if len(name) < 3:

            QMessageBox.warning(
                self,
                "Nome inválido",
                "O nome do projeto deve possuir pelo menos 3 caracteres.",
            )

            self.name_edit.setFocus()

            return False

        return True

    # ==================================================
    # Métodos auxiliares
    # ==================================================

    def current_name(self):
        """
        Retorna o nome informado.
        """

        return self.name_edit.text().strip()

    # --------------------------------------------------

    def current_category(self):
        """
        Retorna a categoria selecionada.
        """

        return self.category_combo.currentText().strip()

    # --------------------------------------------------

    def current_location(self):
        """
        Retorna o local informado.
        """

        return self.location_edit.text().strip()

    # --------------------------------------------------

    def current_responsible(self):
        """
        Retorna o responsável informado.
        """

        return self.responsible_edit.text().strip()

    # --------------------------------------------------

    def current_notes(self):
        """
        Retorna as observações.
        """

        return self.notes_edit.toPlainText().strip()

    # --------------------------------------------------

    def is_favorite(self):
        """
        Indica se o projeto é favorito.
        """

        return self.favorite_switch.is_checked()

    # --------------------------------------------------

    def is_active(self):
        """
        Indica se o projeto está ativo.
        """

        return self.active_switch.is_checked()
    # ==================================================
    # Retorno
    # ==================================================

    def get_entity(self) -> Project:
        """
        Retorna a entidade preenchida com os dados do formulário.
        """

        project = self.entity

        if project is None:
            project = Project()

        project.name = self.current_name()

        project.category = self.current_category()

        project.location = self.current_location()

        project.responsible = (
            self.current_responsible()
        )

        project.notes = self.current_notes()

        project.favorite = (
            self.is_favorite()
        )

        project.active = (
            self.is_active()
        )

        return project