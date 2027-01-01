"""
Audio Copilot

Official Driver Framework

Plugin Validator.
"""

from __future__ import annotations

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


class PluginValidator:
    """
    Responsável por validar Official Driver Plugins.
    """

    REQUIRED_ATTRIBUTES = (
        "plugin_id",
        "plugin_name",
        "manufacturer",
        "version",
        "framework_version",
        "supported_families",
        "supported_models",
        "enabled",
        "official",
    )

    def validate(
        self,
        plugin: OfficialDriverPlugin,
    ) -> bool:
        """
        Valida um Official Driver Plugin.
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

        if not isinstance(
            plugin.supported_families,
            tuple,
        ):
            return False

        if not isinstance(
            plugin.supported_models,
            tuple,
        ):
            return False

        return True

    def validate_or_raise(
        self,
        plugin: OfficialDriverPlugin,
    ) -> None:
        """
        Valida um Official Driver Plugin.

        Raises
        ------
        ValueError
            Caso o plugin seja inválido.
        """

        if not self.validate(plugin):
            raise ValueError(
                "Invalid Official Driver Plugin."
            )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}()"
        )


__all__ = [
    "PluginValidator",
]

