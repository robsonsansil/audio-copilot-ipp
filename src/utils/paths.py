"""
Audio Copilot 

Funções para localização de diretórios da aplicação.
"""

from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = ROOT_DIR / "frontend" / "assets"

DATABASE_DIR = ROOT_DIR / "database"

# ==========================================================
# Recursos Visuais
# ==========================================================

RESOURCES_DIR = ROOT_DIR / "resources"

ICONS_DIR = RESOURCES_DIR / "icons"

IMAGES_DIR = RESOURCES_DIR / "images"

THEMES_DIR = RESOURCES_DIR / "themes"


