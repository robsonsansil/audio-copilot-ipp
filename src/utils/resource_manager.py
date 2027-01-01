"""
Audio Copilot 

Gerenciador de recursos visuais.

Responsável por transformar os caminhos retornados pela
ResourceLibrary em objetos do Qt.
"""

from PySide6.QtGui import (
    QIcon,
    QPixmap,
    QImage,
)

from utils.resource_library import ResourceLibrary


class ResourceManager:
    """
    Gerenciador centralizado de recursos visuais.
    """

    # ==================================================
    # Ícones
    # ==================================================

    @staticmethod
    def icon(
        category: str,
        name: str,
    ) -> QIcon:
        """
        Retorna um QIcon.
        """

        return QIcon(
            str(
                ResourceLibrary.icon(
                    category,
                    name,
                )
            )
        )

    # ==================================================
    # Imagens
    # ==================================================

    @staticmethod
    def pixmap(
        category: str,
        name: str,
    ) -> QPixmap:
        """
        Retorna um QPixmap.
        """

        return QPixmap(
            str(
                ResourceLibrary.image(
                    category,
                    name,
                )
            )
        )

    # ==================================================
    # QImage
    # ==================================================

    @staticmethod
    def image(
        category: str,
        name: str,
    ) -> QImage:
        """
        Retorna um QImage.
        """

        return QImage(
            str(
                ResourceLibrary.image(
                    category,
                    name,
                )
            )
        )

    # ==================================================
    # Logos
    # ==================================================

    @staticmethod
    def logo(
        name: str,
    ) -> QPixmap:
        """
        Retorna um logo.
        """

        return QPixmap(
            str(
                ResourceLibrary.image(
                    "logos",
                    name,
                )
            )
        )


