"""
Audio Copilot IPP

Página base para operações de CRUD.
"""

from PySide6.QtWidgets import QMessageBox

from frontend.components.data_table import DataTable
from frontend.components.page_template import PageTemplate
from frontend.components.search_bar import SearchBar

from utils.text import normalize_text


class CrudPage(PageTemplate):
    """
    Página base reutilizável para todos os CRUDs.
    """

    # ==================================================
    # Configuração
    # ==================================================

    TITLE = ""

    SUBTITLE = ""

    ENTITY_NAME = "Registro"

    SEARCH_PLACEHOLDER = "Pesquisar..."

    TABLE_COLUMNS = []

    REPOSITORY_CLASS = None

    DIALOG_CLASS = None

    # ==================================================

    def __init__(self):
        super().__init__(
            title=self.TITLE,
            subtitle=self.SUBTITLE,
            show_toolbar=True,
        )

        if self.REPOSITORY_CLASS is None:
            raise ValueError(
                "REPOSITORY_CLASS não definido."
            )

        if self.DIALOG_CLASS is None:
            raise ValueError(
                "DIALOG_CLASS não definido."
            )

        self.repository = self.REPOSITORY_CLASS()

        self._all_objects = []

        self._filtered_objects = []

        self._search_index = []

        self.build_search()

        self.build_table()

        self.connect_toolbar()

        self.connect_table()

        self.connect_search()

        self.reload()

    # ==================================================
    # Interface
    # ==================================================

    def build_search(self):
        """
        Cria a barra de pesquisa.
        """

        self.search_bar = SearchBar(
            self.SEARCH_PLACEHOLDER
        )

        self.add_content_widget(
            self.search_bar
        )

    # --------------------------------------------------

    def build_table(self):
        """
        Cria a tabela principal.
        """

        self.table = DataTable(
            columns=self.TABLE_COLUMNS
        )

        self.add_content_widget(
            self.table
        )

    # ==================================================
    # Conexões
    # ==================================================

    def connect_toolbar(self):
        """
        Conecta os botões da toolbar.
        """

        self.toolbar.btn_new.clicked.connect(
            self.new_item
        )

        self.toolbar.btn_edit.clicked.connect(
            self.edit_item
        )

        self.toolbar.btn_duplicate.clicked.connect(
            self.duplicate_item
        )

        self.toolbar.btn_delete.clicked.connect(
            self.delete_item
        )

        self.toolbar.btn_refresh.clicked.connect(
            self.reload
        )

    # --------------------------------------------------

    def connect_table(self):
        """
        Conecta os eventos da tabela.
        """

        self.table.selection_changed.connect(
            self.update_buttons
        )

        self.table.open_requested.connect(
            self.edit_item
        )

        self.table.edit_requested.connect(
            self.edit_item
        )

        self.table.duplicate_requested.connect(
            self.duplicate_item
        )

        self.table.delete_requested.connect(
            self.delete_item
        )

    # --------------------------------------------------

    def connect_search(self):
        """
        Conecta a pesquisa.
        """

        self.search_bar.search_edit.textChanged.connect(
            self.filter_items
        )

    # ==================================================
    # Dados
    # ==================================================

    def reload(self):
        """
        Recarrega os registros.
        """

        self._all_objects = self.repository.get_all()

        self._search_index = [

            normalize_text(
                obj.searchable_text()
            )

            for obj in self._all_objects

        ]

        self.filter_items()

    # --------------------------------------------------

    def filter_items(self):
        """
        Filtra os registros.
        """

        text = normalize_text(
            self.search_bar.search_edit.text()
        )

        self._filtered_objects = []

        if not text:

            self._filtered_objects = list(
                self._all_objects
            )

        else:

            for obj, index in zip(
                self._all_objects,
                self._search_index,
            ):

                if text in index:

                    self._filtered_objects.append(
                        obj
                    )

        self.refresh_table()

    # --------------------------------------------------

    def refresh_table(self):
        """
        Atualiza a tabela.
        """

        rows = [

            obj.to_row()

            for obj in self._filtered_objects

        ]

        self.table.set_data(
            rows,
            objects=self._filtered_objects,
        )

        self.update_buttons()

    # ==================================================
    # Interface
    # ==================================================

    def update_buttons(self):
        """
        Atualiza o estado dos botões.
        """

        enabled = self.table.has_selection()

        self.toolbar.btn_edit.setEnabled(
            enabled
        )

        self.toolbar.btn_duplicate.setEnabled(
            enabled
        )

        self.toolbar.btn_delete.setEnabled(
            enabled
        )

    # ==================================================
    # Auxiliares
    # ==================================================

    def selected(self):
        """
        Retorna o objeto selecionado.
        """

        return self.table.selected()

    # --------------------------------------------------

    def create_dialog(
        self,
        entity=None,
    ):
        """
        Cria o diálogo correspondente.
        """

        return self.DIALOG_CLASS(
            self,
            entity=entity,
        )

    # ==================================================
    # CRUD
    # ==================================================

    def new_item(self):
        """
        Cria um novo registro.
        """

        dialog = self.create_dialog()

        if not dialog.exec():
            return

        entity = dialog.get_entity()

        self.repository.add(entity)

        self.reload()

    # --------------------------------------------------

    def edit_item(self):
        """
        Edita o registro selecionado.
        """

        entity = self.selected()

        if entity is None:
            return

        dialog = self.create_dialog(entity)

        if not dialog.exec():
            return

        entity = dialog.get_entity()

        self.repository.update(entity)

        self.reload()

    # --------------------------------------------------

    def duplicate_item(self):
        """
        Duplica o registro selecionado.
        """

        entity = self.selected()

        if entity is None:
            return

        entity = entity.copy()

        if hasattr(entity, "name"):

            entity.name += " (Cópia)"

        dialog = self.create_dialog(entity)

        if not dialog.exec():
            return

        entity = dialog.get_entity()

        self.repository.add(entity)

        self.reload()

    # --------------------------------------------------

    def delete_item(self):
        """
        Remove o registro selecionado.
        """

        entity = self.selected()

        if entity is None:
            return

        answer = QMessageBox.question(
            self,
            f"Excluir {self.ENTITY_NAME}",
            (
                f"Deseja realmente excluir "
                f"este(a) {self.ENTITY_NAME.lower()}?"
            ),
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )

        if answer != QMessageBox.Yes:
            return

        self.repository.delete(
            entity.id
        )

        self.reload()