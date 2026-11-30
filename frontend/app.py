"""
Audio Copilot IPP

Ponto de entrada da aplicação Desktop.
"""

import sys

from PySide6.QtWidgets import QApplication

from frontend.main_window import MainWindow
from backend.services import ServiceLocator


def main():
    app = QApplication(sys.argv)

    # Inicializa os serviços
    services = ServiceLocator()
    services.initialize()

    # Cria a janela principal
    window = MainWindow()
    window.show()

    # Encerra os serviços ao fechar a aplicação
    exit_code = app.exec()

    services.shutdown()

    sys.exit(exit_code)


if __name__ == "__main__":
    main()