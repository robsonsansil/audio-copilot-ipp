"""
Audio Copilot IPP

Diálogo de criação e edição de Presets.
"""

from PySide6.QtWidgets import (
    QComboBox,
    QLineEdit,
    QMessageBox,
)

from database.models.preset import Preset

from frontend.dialogs.base_entity_dialog import (
    BaseEntityDialog,
)

from frontend.components.form_section import (
    FormSection,
)

from frontend.components.form_switch import (
    FormSwitch,
)


class PresetDialog(BaseEntityDialog):
    """
    Diálogo para criação e edição de Presets.
    """

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(
        self,
        parent=None,
        entity: Preset | None = None,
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
                "Novo Preset"
            )

            self.set_subtitle(
                "Cadastre um novo preset para a Biblioteca Inteligente."
            )

        else:

            self.set_title(
                "Editar Preset"
            )

            self.set_subtitle(
                "Edite as informações do preset selecionado."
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
            "Ex.: Violão Martin"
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
                "Voz",
                "Violão",
                "Guitarra",
                "Baixo",
                "Teclado",
                "Bateria",
                "Percussão",
                "Playback",
                "Pastor",
                "Coral",
                "Outros",
            ]

        )

        self.add_widget(

            FormSection(
                "Categoria",
                self.category_combo,
            )

        )

        # ----------------------------------------------
        # Tipo
        # ----------------------------------------------

        self.type_combo = QComboBox()

        self.type_combo.addItems(

            [
                "Microfone",
                "Instrumento",
                "Playback",
                "Mix",
                "Monitor",
                "Sistema",
            ]

        )

        self.add_widget(

            FormSection(
                "Tipo",
                self.type_combo,
            )

        )

        # ----------------------------------------------
        # Opções
        # ----------------------------------------------

        self.favorite_switch = FormSwitch(
            "Favorito"
        )

        self.active_switch = FormSwitch(
            "Preset ativo",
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
        Carrega os dados do preset para o formulário.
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
        # Tipo
        # ----------------------------------------------

        index = self.type_combo.findText(
            self.entity.preset_type
        )

        if index >= 0:

            self.type_combo.setCurrentIndex(
                index
            )

        else:

            self.type_combo.setEditText(
                self.entity.preset_type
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
                "Informe o nome do preset.",
            )

            self.name_edit.setFocus()

            return False

        if len(name) < 3:

            QMessageBox.warning(
                self,
                "Nome inválido",
                "O nome do preset deve possuir pelo menos 3 caracteres.",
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

    def current_type(self):
        """
        Retorna o tipo selecionado.
        """

        return self.type_combo.currentText().strip()

    # --------------------------------------------------

    def is_favorite(self):
        """
        Indica se o preset é favorito.
        """

        return self.favorite_switch.is_checked()

    # --------------------------------------------------

    def is_active(self):
        """
        Indica se o preset está ativo.
        """

        return self.active_switch.is_checked()
    # ==================================================
    # Retorno
    # ==================================================

    def get_entity(self) -> Preset:
        """
        Retorna a entidade preenchida com os dados do formulário.
        """

        entity_id = None

        if self.entity is not None:
            entity_id = self.entity.id

        return Preset(
            id=entity_id,
            name=self.current_name(),
            category=self.current_category(),
            preset_type=self.current_type(),
            favorite=self.is_favorite(),
            active=self.is_active(),
        )

    # ==================================================
    # Interface pública
    # ==================================================

    def entity_data(self) -> Preset:
        """
        Alias para get_entity().

        Mantém compatibilidade com futuras versões
        do sistema.
        """

        return self.get_entity()