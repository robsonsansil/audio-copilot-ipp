"""
Audio Copilot IPP

Diálogo de criação e edição de Eventos.
"""

from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QLineEdit,
    QMessageBox,
    QTextEdit,
    QTimeEdit,
)

from PySide6.QtCore import (
    QDate,
    QTime,
)

from database.models.event import Event

from database.repositories.project_repository import (
    ProjectRepository,
)

from frontend.dialogs.base_entity_dialog import (
    BaseEntityDialog,
)

from frontend.components.form_section import (
    FormSection,
)

from frontend.components.form_switch import (
    FormSwitch,
)


class EventDialog(BaseEntityDialog):
    """
    Diálogo para criação e edição de Eventos.
    """

    # ==================================================
    # Inicialização
    # ==================================================

    def __init__(
        self,
        parent=None,
        entity: Event | None = None,
    ):
        self.project_repository = (
            ProjectRepository()
        )

        self.projects = (
            self.project_repository.get_all()
        )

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
                "Novo Evento"
            )

            self.set_subtitle(
                "Cadastre um novo evento baseado em um projeto."
            )

        else:

            self.set_title(
                "Editar Evento"
            )

            self.set_subtitle(
                "Edite as informações do evento selecionado."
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
        # Projeto
        # ----------------------------------------------

        self.project_combo = QComboBox()

        for project in self.projects:

            self.project_combo.addItem(
                project.name,
                project.id,
            )

        self.add_widget(

            FormSection(
                "Projeto",
                self.project_combo,
                required=True,
            )

        )

        # ----------------------------------------------
        # Data
        # ----------------------------------------------

        self.date_edit = QDateEdit()

        self.date_edit.setCalendarPopup(
            True
        )

        self.date_edit.setDate(
            QDate.currentDate()
        )

        self.add_widget(

            FormSection(
                "Data",
                self.date_edit,
            )

        )

        # ----------------------------------------------
        # Hora
        # ----------------------------------------------

        self.time_edit = QTimeEdit()

        self.time_edit.setTime(
            QTime.currentTime()
        )

        self.time_edit.setDisplayFormat(
            "HH:mm"
        )

        self.add_widget(

            FormSection(
                "Hora",
                self.time_edit,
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
        # Operador
        # ----------------------------------------------

        self.operator_edit = QLineEdit()

        self.operator_edit.setPlaceholderText(
            "Ex.: Robson"
        )

        self.add_widget(

            FormSection(
                "Operador",
                self.operator_edit,
            )

        )

        # ----------------------------------------------
        # Status
        # ----------------------------------------------

        self.status_combo = QComboBox()

        self.status_combo.addItems(

            [
                "Planejado",
                "Preparando",
                "Em andamento",
                "Concluído",
                "Cancelado",
            ]

        )

        self.add_widget(

            FormSection(
                "Status",
                self.status_combo,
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
            "Evento ativo",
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
        Carrega os dados do evento para o formulário.
        """

        self.name_edit.setText(
            self.entity.name
        )

        # ----------------------------------------------
        # Projeto
        # ----------------------------------------------

        for index in range(
            self.project_combo.count()
        ):

            if (
                self.project_combo.itemData(index)
                == self.entity.project_id
            ):

                self.project_combo.setCurrentIndex(
                    index
                )

                break

        # ----------------------------------------------
        # Data
        # ----------------------------------------------

        if self.entity.event_date:

            date = QDate.fromString(
                self.entity.event_date,
                "yyyy-MM-dd",
            )

            if date.isValid():

                self.date_edit.setDate(
                    date
                )

        # ----------------------------------------------
        # Hora
        # ----------------------------------------------

        if self.entity.event_time:

            time = QTime.fromString(
                self.entity.event_time,
                "HH:mm",
            )

            if time.isValid():

                self.time_edit.setTime(
                    time
                )

        # ----------------------------------------------
        # Local
        # ----------------------------------------------

        self.location_edit.setText(
            self.entity.location
        )

        # ----------------------------------------------
        # Operador
        # ----------------------------------------------

        self.operator_edit.setText(
            self.entity.operator
        )

        # ----------------------------------------------
        # Status
        # ----------------------------------------------

        index = self.status_combo.findText(
            self.entity.status
        )

        if index >= 0:

            self.status_combo.setCurrentIndex(
                index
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
                "Informe o nome do evento.",
            )

            self.name_edit.setFocus()

            return False

        if len(name) < 3:

            QMessageBox.warning(
                self,
                "Nome inválido",
                "O nome do evento deve possuir pelo menos 3 caracteres.",
            )

            self.name_edit.setFocus()

            return False

        if self.project_combo.currentIndex() < 0:

            QMessageBox.warning(
                self,
                "Projeto",
                "Selecione um projeto.",
            )

            self.project_combo.setFocus()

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

    def current_project_id(self):
        """
        Retorna o ID do projeto selecionado.
        """

        return self.project_combo.currentData()

    # --------------------------------------------------

    def current_event_date(self):
        """
        Retorna a data do evento.
        """

        return self.date_edit.date().toString(
            "yyyy-MM-dd"
        )

    # --------------------------------------------------

    def current_event_time(self):
        """
        Retorna o horário do evento.
        """

        return self.time_edit.time().toString(
            "HH:mm"
        )

    # --------------------------------------------------

    def current_location(self):
        """
        Retorna o local.
        """

        return self.location_edit.text().strip()

    # --------------------------------------------------

    def current_operator(self):
        """
        Retorna o operador.
        """

        return self.operator_edit.text().strip()

    # --------------------------------------------------

    def current_status(self):
        """
        Retorna o status.
        """

        return self.status_combo.currentText()

    # --------------------------------------------------

    def current_notes(self):
        """
        Retorna as observações.
        """

        return self.notes_edit.toPlainText().strip()

    # --------------------------------------------------

    def is_favorite(self):
        """
        Indica se o evento é favorito.
        """

        return self.favorite_switch.is_checked()

    # --------------------------------------------------

    def is_active(self):
        """
        Indica se o evento está ativo.
        """

        return self.active_switch.is_checked()
    # ==================================================
    # Retorno
    # ==================================================

    def get_entity(self) -> Event:
        """
        Retorna a entidade preenchida com os dados do formulário.
        """

        event = self.entity

        if event is None:
            event = Event()

        event.name = self.current_name()

        event.project_id = (
            self.current_project_id()
        )

        event.event_date = (
            self.current_event_date()
        )

        event.event_time = (
            self.current_event_time()
        )

        event.location = (
            self.current_location()
        )

        event.operator = (
            self.current_operator()
        )

        event.status = (
            self.current_status()
        )

        event.notes = (
            self.current_notes()
        )

        event.favorite = (
            self.is_favorite()
        )

        event.active = (
            self.is_active()
        )

        return event