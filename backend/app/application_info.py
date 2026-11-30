"""
Audio Copilot IPP

Informações da aplicação.
"""

from pathlib import Path
from datetime import datetime

from app.configuration_manager import ConfigurationManager


class ApplicationInfo:
    """Fornece informações da aplicação."""

    def __init__(self):

        # Configurações da aplicação
        self.config = ConfigurationManager()

        # Diretório raiz do projeto
        self.project_root = Path(__file__).resolve().parents[2]

        # Data e hora de inicialização
        self.started_at = datetime.now()

    @property
    def name(self):
        return self.config.app_name

    @property
    def version(self):
        return self.config.version

    @property
    def language(self):
        return self.config.language

    @property
    def environment(self):
        return self.config.environment

    @property
    def root_directory(self):
        return str(self.project_root)

    @property
    def start_time(self):
        return self.started_at.strftime("%d/%m/%Y %H:%M:%S")