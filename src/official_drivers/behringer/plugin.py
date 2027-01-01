"""
Audio Copilot

Official Driver Plugin
Behringer

Plugin principal da Behringer.
"""

from .metadata import (
    BEHRINGER_METADATA,
    BehringerMetadata,
)


class BehringerOfficialPlugin:
    """
    Plugin Oficial da Behringer.

    Responsável por registrar o fabricante junto ao
    Console Driver Framework.

    A implementação da família X32 será
    adicionada nas próximas etapas do I-112.
    """

    def __init__(self) -> None:
        self._metadata = BEHRINGER_METADATA

    @property
    def metadata(self) -> BehringerMetadata:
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
    def plugin_name(self) -> str:
        """
        Nome do plugin.
        """
        return self._metadata.plugin_name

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
    def description(self) -> str:
        """
        Descrição do plugin.
        """
        return self._metadata.description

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


BEHRINGER_PLUGIN = BehringerOfficialPlugin()
