"""
Audio Copilot 

Biblioteca central de recursos visuais.
"""

from pathlib import Path

from utils.paths import (
    ICONS_DIR,
    IMAGES_DIR,
    THEMES_DIR,
)


class ResourceLibrary:
    """
    Centraliza o acesso aos recursos visuais do sistema.
    """

    # ==================================================
    # Ícones
    # ==================================================

    @staticmethod
    def icon(category: str, name: str, extension: str = "svg") -> Path:
        """
        Retorna o caminho de um ícone.

        Exemplo:
            icons/actions/save.svg
        """

        return ICONS_DIR / category / f"{name}.{extension}"

    # ==================================================
    # Imagens
    # ==================================================

    @staticmethod
    def image(category: str, name: str, extension: str = "png") -> Path:
        """
        Retorna o caminho de uma imagem.
        """

        return IMAGES_DIR / category / f"{name}.{extension}"

    # ==================================================
    # Temas
    # ==================================================

    @staticmethod
    def theme(theme: str) -> Path:
        """
        Retorna a pasta do tema.
        """

        return THEMES_DIR / theme


