"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin Validator.
"""

from ..plugin import SoundcraftPlugin


class PluginValidator:
    """
    Responsável por validar Plugins Oficiais.

    Nesta primeira implementação são verificadas
    apenas as informações essenciais do plugin.
    """

    REQUIRED_ATTRIBUTES = (
        "plugin_id",
        "manufacturer",
        "version",
        "framework_version",
        "supported_families",
        "supported_models",
        "enabled",
        "official",
    )

    def validate(self, plugin: SoundcraftPlugin) -> bool:
        """
        Valida um Plugin Oficial.

        Returns
        -------
        bool
            True se o plugin for considerado válido.
        """
        for attribute in self.REQUIRED_ATTRIBUTES:
            if not hasattr(plugin, attribute):
                return False

        if not plugin.plugin_id:
            return False

        if not plugin.manufacturer:
            return False

        if not plugin.version:
            return False

        if not plugin.framework_version:
            return False

        if not isinstance(plugin.supported_families, tuple):
            return False

        if not isinstance(plugin.supported_models, tuple):
            return False

        return True

    def validate_or_raise(self, plugin: SoundcraftPlugin) -> None:
        """
        Valida o plugin.

        Raises
        ------
        ValueError
            Caso o plugin seja inválido.
        """
        if not self.validate(plugin):
            raise ValueError("Invalid Soundcraft Official Driver Plugin.")