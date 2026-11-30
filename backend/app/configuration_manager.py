"""
Audio Copilot IPP

Gerenciador central de configurações.
"""

from pathlib import Path
import json
import sys


class ConfigurationManager:
    """Gerencia todas as configurações da aplicação."""

    def __init__(self):

        self.project_root = Path(__file__).resolve().parents[2]

        self.config_file = self.project_root / "config" / "app.json"

        self._data = {}

        self.load()

    def load(self):
        """Carrega o arquivo de configuração."""

        if not self.config_file.exists():
            print()
            print("ERRO")
            print("----------------------------------------")
            print("Arquivo de configuração não encontrado:")
            print(self.config_file)
            print()
            print("O Audio Copilot será encerrado.")
            sys.exit(1)

        try:
            with open(self.config_file, "r", encoding="utf-8") as file:
                self._data = json.load(file)

        except json.JSONDecodeError:
            print()
            print("ERRO")
            print("----------------------------------------")
            print("O arquivo app.json está inválido.")
            print("Verifique a sintaxe do JSON.")
            print()
            print("O Audio Copilot será encerrado.")
            sys.exit(1)

    # ==================================================
    # Application
    # ==================================================

    @property
    def app_name(self):
        return self._data.get("application", {}).get("name", "")

    @property
    def version(self):
        return self._data.get("application", {}).get("version", "")

    @property
    def language(self):
        return self._data.get("application", {}).get("language", "")

    @property
    def environment(self):
        return self._data.get("application", {}).get("environment", "")

    # ==================================================
    # UI24R
    # ==================================================

    @property
    def ui24r_host(self):
        return self._data.get("ui24r", {}).get("host", "")

    @property
    def ui24r_port(self):
        return self._data.get("ui24r", {}).get("port", 80)