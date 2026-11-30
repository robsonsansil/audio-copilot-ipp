"""
Audio Copilot IPP

Registro central de serviços da aplicação.
"""

from database.database_manager import DatabaseManager


class ServiceLocator:
    """
    Disponibiliza os serviços compartilhados da aplicação.
    """

    def __init__(self):
        self.database = DatabaseManager()

    def initialize(self):
        """
        Inicializa todos os serviços.
        """

        self.database.connect()

    def shutdown(self):
        """
        Finaliza todos os serviços.
        """

        self.database.disconnect()