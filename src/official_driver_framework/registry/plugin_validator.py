"""
Audio Copilot

Official Driver Framework

Plugin Validator.
"""

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


class PluginValidator:
    """
    ResponsÃ¡vel por validar Plugins Oficiais.
    """

    REQUIRED_ATTRIBUTES = (
        "plugin_id",
        "plugin_name",
        "manufacturer",
        "version",
        "framework_version",
        "supported_families",
        "supported_models",
    )

    def validate(
        self,
        plugin: OfficialDriverPlugin,
    ) -> bool:
        """
        Valida um Plugin Oficial.
        """

        for attribute in self.REQUIRED_ATTRIBUTES:
            if not hasattr(plugin, attribute):
                return False

        if not plugin.plugin_id:
            return False

        if not plugin.plugin_name:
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

    def validate_or_raise(
        self,
        plugin: OfficialDriverPlugin,
    ) -> None:
        """
        Valida um Plugin Oficial.

        Raises
        ------
        ValueError
            Caso o plugin seja invÃ¡lido.
        """

        if not self.validate(plugin):
            raise ValueError(
                "Invalid Official Driver Plugin."
            )


__all__ = [
    "PluginValidator",
]

