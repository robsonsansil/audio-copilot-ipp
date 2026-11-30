"""
Audio Copilot IPP

Barra de filtros da Biblioteca Inteligente.
"""

from PySide6.QtCore import Signal

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QCheckBox,
    QPushButton,
)


class LibraryFilterBar(QWidget):
    """
    Barra de filtros reutilizável.

    Permite filtrar:

    • Categoria
    • Favoritos
    • Apenas ativos
    """

    filters_changed = Signal()

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        # ==================================================
        # Categoria
        # ==================================================

        lbl_category = QLabel("Categoria")

        self.category = QComboBox()

        self.category.setMinimumWidth(180)

        self.category.addItem("Todas")

        # ==================================================
        # Favoritos
        # ==================================================

        self.favorite = QCheckBox(
            "Somente favoritos"
        )

        # ==================================================
        # Ativos
        # ==================================================

        self.active = QCheckBox(
            "Somente ativos"
        )

        self.active.setChecked(True)

        # ==================================================
        # Limpar
        # ==================================================

        self.btn_clear = QPushButton(
            "Limpar filtros"
        )

        # ==================================================
        # Layout
        # ==================================================

        layout.addWidget(lbl_category)

        layout.addWidget(self.category)

        layout.addWidget(self.favorite)

        layout.addWidget(self.active)

        layout.addStretch()

        layout.addWidget(self.btn_clear)

        # ==================================================
        # Eventos
        # ==================================================

        self.category.currentIndexChanged.connect(
            self.filters_changed.emit
        )

        self.favorite.toggled.connect(
            self.filters_changed.emit
        )

        self.active.toggled.connect(
            self.filters_changed.emit
        )

        self.btn_clear.clicked.connect(
            self.clear
        )

    # ==================================================
    # Categoria
    # ==================================================

    def set_categories(
        self,
        categories,
    ):
        """
        Atualiza a lista de categorias.
        """

        current = self.selected_category()

        self.category.blockSignals(True)

        self.category.clear()

        self.category.addItem("Todas")

        for category in sorted(categories):

            if category:

                self.category.addItem(category)

        index = self.category.findText(current)

        if index >= 0:
            self.category.setCurrentIndex(index)

        self.category.blockSignals(False)

    # --------------------------------------------------

    def selected_category(self):
        """
        Categoria selecionada.
        """

        return self.category.currentText()

    # ==================================================
    # Estado
    # ==================================================

    def only_favorites(self):
        """
        Filtrar apenas favoritos.
        """

        return self.favorite.isChecked()

    # --------------------------------------------------

    def only_active(self):
        """
        Filtrar apenas registros ativos.
        """

        return self.active.isChecked()

    # ==================================================
    # Limpeza
    # ==================================================

    def clear(self):
        """
        Limpa todos os filtros.
        """

        self.category.setCurrentIndex(0)

        self.favorite.setChecked(False)

        self.active.setChecked(True)

        self.filters_changed.emit()

    # ==================================================
    # Utilidades
    # ==================================================

    def current_filters(self):
        """
        Retorna os filtros atuais.
        """

        return {
            "category": self.selected_category(),
            "favorite": self.only_favorites(),
            "active": self.only_active(),
        }