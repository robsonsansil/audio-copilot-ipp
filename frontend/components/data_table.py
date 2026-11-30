"""
Audio Copilot IPP

Componente genérico de tabela.

Esta classe é utilizada por todas as páginas que precisam
listar informações em formato tabular.
"""

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QAction, QKeyEvent
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMenu,
)


# ==========================================================
# Tabela interna
# ==========================================================


class InternalTable(QTableWidget):
    """
    Implementação interna da tabela.

    Centraliza os eventos do mouse e teclado para manter
    a DataTable simples e reutilizável.
    """

    open_requested = Signal()

    # --------------------------------------------------

    def mouseDoubleClickEvent(self, event):
        """
        Duplo clique abre o registro.
        """

        super().mouseDoubleClickEvent(event)

        self.open_requested.emit()

    # --------------------------------------------------

    def keyPressEvent(self, event: QKeyEvent):
        """
        Enter abre o registro.
        """

        if event.key() in (
            Qt.Key_Return,
            Qt.Key_Enter,
        ):
            self.open_requested.emit()
            return

        super().keyPressEvent(event)


# ==========================================================
# DataTable
# ==========================================================


class DataTable(QWidget):
    """
    Tabela reutilizável do Audio Copilot IPP.
    """

    # ==================================================
    # Sinais
    # ==================================================

    # Mudança de seleção
    selection_changed = Signal()

    # Abrir registro
    open_requested = Signal()

    # Menu de contexto
    edit_requested = Signal()
    duplicate_requested = Signal()
    delete_requested = Signal()

    # --------------------------------------------------

    def __init__(self, columns=None):
        super().__init__()

        if columns is None:
            columns = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.table = InternalTable()

        # ID do último registro selecionado
        self._selected_id = None

        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(columns)
        header_item = self.table.horizontalHeaderItem(0)

        if header_item is not None:

            header_item.setTextAlignment(
                Qt.AlignmentFlag.AlignCenter
            )


        # ==================================================
        # Colunas
        # ==================================================

        header = self.table.horizontalHeader()

        if columns:

            # Coluna Favoritos
            header.setSectionResizeMode(
                0,
                QHeaderView.Fixed,
            )

            self.table.setColumnWidth(
                0,
                40,
            )

            # Coluna Nome ocupa o espaço restante
            if len(columns) > 1:

                header.setSectionResizeMode(
                    1,
                    QHeaderView.Stretch,
                )

            # Demais colunas ajustam ao conteúdo
            for column in range(2, len(columns)):

                header.setSectionResizeMode(
                    column,
                    QHeaderView.ResizeToContents,
                )

        # ==================================================
        # Aparência
        # ==================================================

        self.table.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.table.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        self.table.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.table.setAlternatingRowColors(True)

        self.table.verticalHeader().setVisible(False)

        self.table.setSortingEnabled(True)

        # ==================================================
        # Menu de contexto
        # ==================================================

        self.table.setContextMenuPolicy(
            Qt.CustomContextMenu
        )

        self.table.customContextMenuRequested.connect(
            self.show_context_menu
        )

        # ==================================================
        # Eventos
        # ==================================================

        self.table.itemSelectionChanged.connect(
            self.selection_changed.emit
        )

        self.table.open_requested.connect(
            self.open_requested.emit
        )

        layout.addWidget(self.table)

    # --------------------------------------------------

    def show_context_menu(self, position):
        """
        Exibe o menu de contexto.
        """

        item = self.table.itemAt(position)

        if item is None:
            return

        self.table.selectRow(item.row())

        menu = QMenu(self)

        action_edit = QAction(
            "Editar",
            self,
        )

        action_duplicate = QAction(
            "Duplicar",
            self,
        )

        action_delete = QAction(
            "Excluir",
            self,
        )

        menu.addAction(action_edit)
        menu.addAction(action_duplicate)
        menu.addSeparator()
        menu.addAction(action_delete)

        action = menu.exec(
            self.table.viewport().mapToGlobal(
                position
            )
        )

        if action == action_edit:
            self.edit_requested.emit()

        elif action == action_duplicate:
            self.duplicate_requested.emit()

        elif action == action_delete:
            self.delete_requested.emit()

    # --------------------------------------------------

    def remember_selection(self):
        """
        Guarda o ID atualmente selecionado.
        """

        self._selected_id = self.selected_id()

    # --------------------------------------------------

    def restore_selection(self):
        """
        Restaura automaticamente a seleção anterior.
        """

        if self._selected_id is None:
            return

        self.select_by_id(self._selected_id)

    # --------------------------------------------------

    def set_data(self, data, objects=None):
        """
        Preenche a tabela.

        Parameters
        ----------
        data : list[list] | list[tuple]

        objects : list | None
            Objetos associados às linhas.
        """

        self.remember_selection()

        self.table.setSortingEnabled(False)

        self.table.setRowCount(len(data))

        if objects is None:
            objects = [None] * len(data)

        for row, values in enumerate(data):

            obj = objects[row]

            for column, value in enumerate(values):

                item = QTableWidgetItem(str(value))

                if column == 0:
                    
                    item.setTextAlignment(
                        Qt.AlignmentFlag.AlignCenter
                    )

                if column == 0:
                    
                    item.setData(
                        Qt.ItemDataRole.UserRole,
                        obj,
                    )

                self.table.setItem(
                    row,
                    column,
                    item,
                )

        self.table.setSortingEnabled(True)

        self.restore_selection()

    # --------------------------------------------------

    def clear(self):
        """
        Limpa a tabela.
        """

        self.table.setRowCount(0)

        self._selected_id = None

    # --------------------------------------------------

    def clear_selection(self):
        """
        Remove a seleção atual.
        """

        self.table.clearSelection()

    # --------------------------------------------------

    def current_row(self):
        """
        Retorna a linha atualmente selecionada.
        """

        return self.table.currentRow()

    # --------------------------------------------------

    def selected_row(self):
        """
        Alias para current_row().
        """

        return self.current_row()

    # --------------------------------------------------

    def has_selection(self):
        """
        Indica se existe uma linha selecionada.
        """

        return self.current_row() >= 0

    # --------------------------------------------------

    def selected_data(self):
        """
        Retorna os dados visíveis da linha selecionada.
        """

        if not self.has_selection():
            return None

        row = self.current_row()

        values = []

        for column in range(
            self.table.columnCount()
        ):

            item = self.table.item(
                row,
                column,
            )

            values.append(
                item.text() if item else ""
            )

        return values

    # --------------------------------------------------

    def selected_object(self):
        """
        Retorna o objeto associado à linha selecionada.
        """

        if not self.has_selection():
            return None

        item = self.table.item(
            self.current_row(),
            0,
        )

        if item is None:
            return None

        return item.data(
            Qt.ItemDataRole.UserRole
        )

    # --------------------------------------------------

    def selected(self):
        """
        Retorna o objeto atualmente selecionado.
        """

        return self.selected_object()

    # --------------------------------------------------

    def selected_id(self):
        """
        Retorna o ID do objeto selecionado.

        Returns
        -------
        int | None
        """

        obj = self.selected()

        if obj is None:
            return None

        return getattr(
            obj,
            "id",
            None,
        )

    # --------------------------------------------------

    def select_by_id(self, object_id):
        """
        Seleciona uma linha pelo ID do objeto.

        Parameters
        ----------
        object_id : int | None
        """

        if object_id is None:
            self.table.clearSelection()
            return

        for row in range(
            self.table.rowCount()
        ):

            item = self.table.item(
                row,
                0,
            )

            if item is None:
                continue

            obj = item.data(
                Qt.ItemDataRole.UserRole
            )

            if obj is None:
                continue

            if getattr(
                obj,
                "id",
                None,
            ) == object_id:

                self.table.selectRow(row)

                self.table.scrollToItem(
                    item,
                    QAbstractItemView.PositionAtCenter,
                )

                return

        # Caso o objeto não exista mais
        self.table.clearSelection()

    # --------------------------------------------------

    def row_count(self):
        """
        Retorna a quantidade de linhas.
        """

        return self.table.rowCount()

    # --------------------------------------------------

    def column_count(self):
        """
        Retorna a quantidade de colunas.
        """

        return self.table.columnCount()

    # --------------------------------------------------

    def object_at(self, row):
        """
        Retorna o objeto associado a uma linha.

        Parameters
        ----------
        row : int

        Returns
        -------
        object | None
        """

        if row < 0:
            return None

        if row >= self.table.rowCount():
            return None

        item = self.table.item(
            row,
            0,
        )

        if item is None:
            return None

        return item.data(
            Qt.ItemDataRole.UserRole
        )