"""
Audio Copilot IPP

Sistema de logs da aplicação.
"""

from pathlib import Path
from datetime import datetime


class Logger:
    """Responsável por registrar eventos da aplicação."""

    def __init__(self):

        # Raiz do projeto
        self.project_root = Path(__file__).resolve().parents[2]

        # Pasta de logs
        self.logs_directory = self.project_root / "logs"

        # Arquivo de log
        self.log_file = self.logs_directory / "audio_copilot.log"

    def info(self, message: str):
        """Registra uma mensagem de informação."""

        self._write("INFO", message)

    def warning(self, message: str):
        """Registra uma mensagem de aviso."""

        self._write("WARNING", message)

    def error(self, message: str):
        """Registra uma mensagem de erro."""

        self._write("ERROR", message)

    def _write(self, level: str, message: str):
        """Grava uma mensagem no arquivo de log."""

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        line = f"[{timestamp}] {level:<7} {message}\n"

        with open(self.log_file, "a", encoding="utf-8") as file:
            file.write(line)