"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin principal da Soundcraft.
"""

from __future__ import annotations

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)

from .metadata import (
    SOUNDCRAFT_METADATA,
)


class SoundcraftPlugin(OfficialDriverPlugin):
    """
    Plugin Oficial da Soundcraft.

    Implementação do Official Driver Framework
    para equipamentos Soundcraft.
    """

    def __init__(self) -> None:
        super().__init__(
            metadata=SOUNDCRAFT_METADATA,
        )

    def _do_load(self) -> None:
        """
        Executa o carregamento específico do plugin.

        A implementação das famílias Ui, Vi e Si
        será adicionada nas próximas etapas.
        """

    def _do_unload(self) -> None:
        """
        Executa o descarregamento específico do plugin.
        """


__all__ = [
    "SoundcraftPlugin",
]

