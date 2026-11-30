"""
Audio Copilot IPP

Diálogo de criação e edição de Equipamentos.
"""

from PySide6.QtWidgets import (
    QComboBox,
    QLineEdit,
    QMessageBox,
    QTextEdit,
)

from database.models.equipment import Equipment

from frontend.dialogs.base_entity_dialog import (
    BaseEntityDialog,
)

from frontend.components.form_section import (
    FormSection,
)

from frontend.components.form_switch import (
    FormSwitch,
)


class EquipmentDialog(BaseEntityDialog):
    """
    Diálogo para criação e edição de Equipamentos.
    """

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(
        self,
        parent=None,
        entity: Equipment | None = None,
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
                "Novo Equipamento"
            )

            self.set_subtitle(
                "Cadastre um novo equipamento da Biblioteca Inteligente."
            )

        else:

            self.set_title(
                "Editar Equipamento"
            )

            self.set_subtitle(
                "Edite as informações do equipamento selecionado."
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
            "Ex.: Shure SM58"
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
                "Microfone",
                "Mesa de Som",
                "Caixa Acústica",
                "Monitor",
                "Amplificador",
                "Instrumento",
                "Notebook",
                "Projetor",
                "Câmera",
                "Cabo",
                "Acessório",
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
        # Fabricante
        # ----------------------------------------------

        self.manufacturer_edit = QLineEdit()

        self.manufacturer_edit.setPlaceholderText(
            "Ex.: Shure"
        )

        self.add_widget(

            FormSection(
                "Fabricante",
                self.manufacturer_edit,
            )

        )

        # ----------------------------------------------
        # Modelo
        # ----------------------------------------------

        self.model_edit = QLineEdit()

        self.model_edit.setPlaceholderText(
            "Ex.: SM58"
        )

        self.add_widget(

            FormSection(
                "Modelo",
                self.model_edit,
            )

        )

        # ----------------------------------------------
        # Número de Série
        # ----------------------------------------------

        self.serial_number_edit = QLineEdit()

        self.add_widget(

            FormSection(
                "Número de Série",
                self.serial_number_edit,
            )

        )

        # ----------------------------------------------
        # Patrimônio
        # ----------------------------------------------

        self.asset_number_edit = QLineEdit()

        self.add_widget(

            FormSection(
                "Patrimônio",
                self.asset_number_edit,
            )

        )
        # ----------------------------------------------
        # Local
        # ----------------------------------------------

        self.location_edit = QLineEdit()

        self.location_edit.setPlaceholderText(
            "Ex.: Sala de Áudio"
        )

        self.add_widget(

            FormSection(
                "Local",
                self.location_edit,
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
            "Equipamento ativo",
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
        Carrega os dados do equipamento para o formulário.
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
        # Fabricante
        # ----------------------------------------------

        self.manufacturer_edit.setText(
            self.entity.manufacturer
        )

        # ----------------------------------------------
        # Modelo
        # ----------------------------------------------

        self.model_edit.setText(
            self.entity.model
        )

        # ----------------------------------------------
        # Número de Série
        # ----------------------------------------------

        self.serial_number_edit.setText(
            self.entity.serial_number
        )

        # ----------------------------------------------
        # Patrimônio
        # ----------------------------------------------

        self.asset_number_edit.setText(
            self.entity.asset_number
        )

        # ----------------------------------------------
        # Local
        # ----------------------------------------------

        self.location_edit.setText(
            self.entity.location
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
                "Informe o nome do equipamento.",
            )

            self.name_edit.setFocus()

            return False

        if len(name) < 3:

            QMessageBox.warning(
                self,
                "Nome inválido",
                "O nome do equipamento deve possuir pelo menos 3 caracteres.",
            )

            self.name_edit.setFocus()

            return False

        return True

    # ==================================================
    # Métodos auxiliares
    # ==================================================

    def current_name(self):
        return self.name_edit.text().strip()

    def current_category(self):
        return self.category_combo.currentText().strip()

    def current_manufacturer(self):
        return self.manufacturer_edit.text().strip()

    def current_model(self):
        return self.model_edit.text().strip()

    def current_serial_number(self):
        return self.serial_number_edit.text().strip()

    def current_asset_number(self):
        return self.asset_number_edit.text().strip()

    def current_location(self):
        return self.location_edit.text().strip()

    def current_notes(self):
        return self.notes_edit.toPlainText().strip()

    def is_favorite(self):
        return self.favorite_switch.is_checked()

    def is_active(self):
        return self.active_switch.is_checked()
    # ==================================================
    # Retorno
    # ==================================================

    def get_entity(self) -> Equipment:
        """
        Retorna a entidade preenchida com os dados do formulário.
        """

        equipment = self.entity

        if equipment is None:
            equipment = Equipment()

        equipment.name = self.current_name()

        equipment.category = (
            self.current_category()
        )

        equipment.manufacturer = (
            self.current_manufacturer()
        )

        equipment.model = (
            self.current_model()
        )

        equipment.serial_number = (
            self.current_serial_number()
        )

        equipment.asset_number = (
            self.current_asset_number()
        )

        equipment.location = (
            self.current_location()
        )

        equipment.notes = (
            self.current_notes()
        )

        equipment.favorite = (
            self.is_favorite()
        )

        equipment.active = (
            self.is_active()
        )

        return equipment