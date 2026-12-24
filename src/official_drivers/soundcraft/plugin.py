"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin principal da Soundcraft.
"""

from .metadata import SOUNDCRAFT_METADATA, SoundcraftMetadata


class SoundcraftPlugin:
    """
    Plugin Oficial da Soundcraft.

    Responsável por registrar o fabricante junto ao
    Console Driver Framework.

    A implementação das famílias (Ui, Vi e Si) será
    adicionada nas próximas etapas do I-111.
    """

    def __init__(self) -> None:
        self._metadata = SOUNDCRAFT_METADATA

    @property
    def metadata(self) -> SoundcraftMetadata:
        """
        Retorna os metadados do plugin.
        """
        return self._metadata

    @property
    def plugin_id(self) -> str:
        """
        Identificador único do plugin.
        """
        return self._metadata.plugin_id

    @property
    def manufacturer(self) -> str:
        """
        Fabricante suportado pelo plugin.
        """
        return self._metadata.manufacturer

    @property
    def version(self) -> str:
        """
        Versão do plugin.
        """
        return self._metadata.version

    @property
    def framework_version(self) -> str:
        """
        Versão mínima do Console Driver Framework.
        """
        return self._metadata.framework_version

    @property
    def supported_families(self) -> tuple[str, ...]:
        """
        Famílias suportadas pelo plugin.
        """
        return self._metadata.supported_families

    @property
    def supported_models(self) -> tuple[str, ...]:
        """
        Modelos suportados pelo plugin.
        """
        return self._metadata.supported_models

    @property
    def enabled(self) -> bool:
        """
        Indica se o plugin está habilitado.
        """
        return self._metadata.enabled

    @property
    def official(self) -> bool:
        """
        Indica se é um Plugin Oficial.
        """
        return self._metadata.official

    def initialize(self) -> None:
        """
        Inicializa o plugin.

        Nesta primeira implementação não há
        nenhuma ação necessária.
        """
        return

    def shutdown(self) -> None:
        """
        Finaliza o plugin.

        Nesta primeira implementação não há
        nenhuma ação necessária.
        """
        return

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(plugin_id='{self.plugin_id}', "
            f"version='{self.version}')"
        )