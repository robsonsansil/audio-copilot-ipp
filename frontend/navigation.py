"""
Audio Copilot IPP

Gerenciador central de navegação.
"""

from PySide6.QtCore import QObject, Signal


class NavigationManager(QObject):
    """
    Centraliza toda a navegação da aplicação.
    """

    page_changed = Signal(int)

    def navigate(self, page_index: int):
        """
        Solicita a mudança de página.
        """
        self.page_changed.emit(page_index)


# Instância global da aplicação
navigation = NavigationManager()