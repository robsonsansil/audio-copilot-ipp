"""
Audio Copilot IPP

Classe principal da aplicação.
"""

from app.startup import Startup


class Application:
    """Representa a aplicação principal."""

    def __init__(self):
        self.startup = Startup()

    def run(self):
        """Inicia a aplicação."""

        self.startup.initialize()