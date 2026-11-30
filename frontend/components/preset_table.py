"""
Audio Copilot IPP

Tabela de presets.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)


class PresetTable(QWidget):
    """Tabela de presets."""

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.table = QTableWidget()

        # Colunas
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels([
            "Nome",
            "Categoria",
            "Tipo"
        ])

        # Ajuste automático das colunas
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        # Seleção por linha inteira
        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        # Apenas uma linha por vez
        self.table.setSelectionMode(
            QTableWidget.SingleSelection
        )

        # Sem edição direta
        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        layout.addWidget(self.table)

        self.load_mock_data()

    def load_mock_data(self):
        """Carrega dados de exemplo."""

        dados = [
            ("Violão Martin", "Violão", "Instrumento"),
            ("Pastor", "Voz", "Microfone"),
            ("Playback", "Playback", "Áudio"),
            ("Cajón", "Percussão", "Instrumento"),
        ]

        self.table.setRowCount(len(dados))

        for linha, valores in enumerate(dados):
            for coluna, valor in enumerate(valores):
                item = QTableWidgetItem(valor)
                self.table.setItem(linha, coluna, item)