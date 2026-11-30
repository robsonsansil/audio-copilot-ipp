"""
Audio Copilot IPP

Diálogo de criação e edição de Canais.
"""

from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLineEdit,
    QMessageBox,
    QSpinBox,
    QVBoxLayout,
)

from database.models.channel import Channel


class ChannelDialog(QDialog):
    """
    Diálogo para criação e edição de canais.
    """

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(self, parent=None, entity=None):
        super().__init__(parent)

        self.channel = entity or Channel()

        self.setWindowTitle("Canal")

        self.resize(500, 420)

        self.build_ui()

        self.load_data()

    # ==================================================
    # Interface
    # ==================================================

    def build_ui(self):
        """
        Cria a interface do diálogo.
        """

        layout = QVBoxLayout(self)

        form = QFormLayout()

        # ----------------------------------------------
        # Número
        # ----------------------------------------------

        self.number_spin = QSpinBox()

        self.number_spin.setRange(1, 128)

        form.addRow(
            "Número",
            self.number_spin,
        )

        # ----------------------------------------------
        # Nome
        # ----------------------------------------------

        self.name_edit = QLineEdit()

        form.addRow(
            "Nome",
            self.name_edit,
        )

        # ----------------------------------------------
        # Cor
        # ----------------------------------------------

        self.color_combo = QComboBox()

        self.colors = [
            ("Vermelho", "red"),
            ("Azul", "blue"),
            ("Verde", "green"),
            ("Amarelo", "yellow"),
            ("Roxo", "purple"),
            ("Laranja", "orange"),
            ("Cinza", "gray"),
            ("Branco", "white"),
            ("Preto", "black"),
        ]

        for text, value in self.colors:
            self.color_combo.addItem(text, value)

        form.addRow(
            "Cor",
            self.color_combo,
        )

        # ----------------------------------------------
        # Grupo
        # ----------------------------------------------

        self.group_combo = QComboBox()

        self.group_combo.addItems([
            "Voz",
            "Cordas",
            "Bateria",
            "Percussão",
            "Teclados",
            "Playback",
            "Pastor",
            "Instrumental",
            "Outros",
        ])

        self.group_combo.setEditable(True)

        form.addRow(
            "Grupo",
            self.group_combo,
        )

        # ----------------------------------------------
        # Tipo de Entrada
        # ----------------------------------------------

        self.input_combo = QComboBox()

        self.input_combo.addItems([
            "XLR",
            "P10",
            "DI Box",
            "USB",
            "Bluetooth",
            "RCA",
        ])

        form.addRow(
            "Entrada",
            self.input_combo,
        )

        # ----------------------------------------------
        # Perfil
        # ----------------------------------------------

        self.profile_combo = QComboBox()

        self.profile_combo.addItem(
            "-- Nenhum --",
            None,
        )

        # Futuramente será carregado do banco.

        form.addRow(
            "Perfil",
            self.profile_combo,
        )

        # ----------------------------------------------
        # Equipamento
        # ----------------------------------------------

        self.equipment_combo = QComboBox()

        self.equipment_combo.addItem(
            "-- Nenhum --",
            None,
        )

        # Futuramente será carregado do banco.

        form.addRow(
            "Equipamento",
            self.equipment_combo,
        )

        layout.addLayout(form)

        # ----------------------------------------------
        # Botões
        # ----------------------------------------------

        self.buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save
            | QDialogButtonBox.StandardButton.Cancel
        )

        self.buttons.accepted.connect(
            self.accept_dialog
        )

        self.buttons.rejected.connect(
            self.reject
        )

        layout.addWidget(self.buttons)

    # ==================================================
    # Dados
    # ==================================================

    def load_data(self):
        """
        Carrega os dados do canal.
        """

        self.number_spin.setValue(
            self.channel.number
        )

        self.name_edit.setText(
            self.channel.name
        )

        # Cor

        for i, (_, value) in enumerate(self.colors):

            if value == self.channel.color:

                self.color_combo.setCurrentIndex(i)

                break

        # Grupo

        index = self.group_combo.findText(
            self.channel.group_name
        )

        if index >= 0:

            self.group_combo.setCurrentIndex(index)

        else:

            self.group_combo.setEditText(
                self.channel.group_name
            )

        # Entrada

        index = self.input_combo.findText(
            self.channel.input_type
        )

        if index >= 0:

            self.input_combo.setCurrentIndex(index)

    # ==================================================
    # Validação
    # ==================================================

    def validate(self):
        """
        Valida os dados informados.
        """

        if not self.name_edit.text().strip():

            QMessageBox.warning(
                self,
                "Validação",
                "Informe o nome do canal.",
            )

            return False

        return True

    # ==================================================
    # Eventos
    # ==================================================

    def accept_dialog(self):
        """
        Salva os dados do formulário.
        """

        if not self.validate():

            return

        self.channel.number = (
            self.number_spin.value()
        )

        self.channel.name = (
            self.name_edit.text().strip()
        )

        self.channel.color = (
            self.color_combo.currentData()
        )

        self.channel.group_name = (
            self.group_combo.currentText().strip()
        )

        self.channel.input_type = (
            self.input_combo.currentText()
        )

        self.channel.profile_id = (
            self.profile_combo.currentData()
        )

        self.channel.equipment_id = (
            self.equipment_combo.currentData()
        )

        self.accept()

    # ==================================================
    # Interface Pública
    # ==================================================

    def get_entity(self):
        """
        Retorna o canal editado.
        """

        return self.channel