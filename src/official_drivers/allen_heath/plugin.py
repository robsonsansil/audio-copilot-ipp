"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Official plugin.
"""

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)

from .metadata import (
    ALLEN_HEATH_METADATA,
)


class AllenHeathPlugin(OfficialDriverPlugin):
    """
    Plugin Oficial da Allen & Heath.

    EspecializaÃ§Ã£o do OfficialDriverPlugin
    para os equipamentos Allen & Heath.
    """

    def __init__(self) -> None:
        super().__init__(
            metadata=ALLEN_HEATH_METADATA,
        )

    def _do_load(self) -> None:
        """
        Executa o carregamento do plugin.

        Nesta etapa nÃ£o hÃ¡ inicializaÃ§Ãµes
        especÃ­ficas do fabricante.
        """

    def _do_unload(self) -> None:
        """
        Executa o descarregamento do plugin.

        Nesta etapa nÃ£o hÃ¡ finalizaÃ§Ãµes
        especÃ­ficas do fabricante.
        """


__all__ = [
    "AllenHeathPlugin",
]
