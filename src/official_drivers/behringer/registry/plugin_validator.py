"""
Audio Copilot

Official Driver Plugin
Behringer

Plugin validator.
"""

from src.official_drivers.behringer.plugin import (
    BehringerOfficialPlugin,
)


class BehringerPluginValidator:
    """
    Responsável por validar um Plugin Oficial Behringer.
    """

    REQUIRED_FIELDS = (
        "plugin_id",
        "manufacturer",
        "plugin_name",
        "version",
        "framework_version",
        "supported_families",
        "supported_models",
    )

    def validate(
        self,
        plugin: BehringerOfficialPlugin,
    ) -> bool:
        """
        Valida o plugin.

        Returns
        -------
        bool
            True quando o plugin é considerado válido.
        """

        metadata = plugin.metadata

        for field in self.REQUIRED_FIELDS:
            value = getattr(metadata, field, None)

            if value is None:
                return False

            if isinstance(value, str) and not value.strip():
                return False

            if isinstance(value, tuple) and len(value) == 0:
                return False

        return (
            metadata.official
            and metadata.enabled
        )
