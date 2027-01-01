"""
Audio Copilot 
App Paths
"""

from pathlib import Path


class AppPaths:
    """
    Centraliza todos os caminhos utilizados
    pelo Audio Copilot .
    """

    # ------------------------------------------------------------------
    # Diretório raiz
    # ------------------------------------------------------------------

    ROOT = Path(__file__).resolve().parents[2]

    # ------------------------------------------------------------------
    # Código
    # ------------------------------------------------------------------

    SRC = ROOT / "src"

    TESTS = ROOT / "tests"

    RESOURCES = ROOT / "resources"

    USER_DATA = ROOT / "user_data"

    # ------------------------------------------------------------------
    # User Data
    # ------------------------------------------------------------------

    BACKUPS = USER_DATA / "backups"

    CACHE = USER_DATA / "cache"

    CONFIG = USER_DATA / "config"

    DATABASES = USER_DATA / "databases"

    EXPORTS = USER_DATA / "exports"

    IMPORTS = USER_DATA / "imports"

    LOGS = USER_DATA / "logs"

    PROJECTS = USER_DATA / "projects"

    TEMP = USER_DATA / "temp"

    WORKSPACE = USER_DATA / "workspace"

    # ------------------------------------------------------------------
    # Configurações
    # ------------------------------------------------------------------

    APP_CONFIG = CONFIG / "app.json"

    AUDIO_CONFIG = CONFIG / "audio.json"

    UI_CONFIG = CONFIG / "ui.json"

    # ------------------------------------------------------------------
    # Banco de Dados
    # ------------------------------------------------------------------

    DATABASE = DATABASES / "audio_copilot.db"

    # ------------------------------------------------------------------
    # Recursos
    # ------------------------------------------------------------------

    ICONS = RESOURCES / "icons"

    ILLUSTRATIONS = RESOURCES / "illustrations"

    LOGOS = RESOURCES / "logos"

    THEMES = RESOURCES / "themes"

    TEMPLATES = RESOURCES / "templates"

    SOURCE = RESOURCES / "source"

    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------

    @classmethod
    def all_directories(cls) -> list[Path]:
        """
        Retorna todos os diretórios utilizados
        pelo sistema.
        """

        return [
            cls.USER_DATA,
            cls.BACKUPS,
            cls.CACHE,
            cls.CONFIG,
            cls.DATABASES,
            cls.EXPORTS,
            cls.IMPORTS,
            cls.LOGS,
            cls.PROJECTS,
            cls.TEMP,
            cls.WORKSPACE,
        ]


