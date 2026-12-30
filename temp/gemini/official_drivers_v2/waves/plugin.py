"""Plugin oficial da Waves baseado em MinimalDriverPlugin (load/unload)."""

from official_driver_framework import PluginContext
from official_driver_framework.templates.minimal_plugin import MinimalDriverPlugin

from .metadata import WAVES_METADATA, WavesMetadata


class WavesPlugin(MinimalDriverPlugin):
    def __init__(
        self,
        metadata: WavesMetadata | None = None,
        context: PluginContext | None = None,
    ) -> None:
        super().__init__(metadata=metadata or WAVES_METADATA, context=context)

    def _do_load(self) -> None:
        if self._context.logger is not None:
            self._context.logger.info("WavesPlugin carregado.")

    def _do_unload(self) -> None:
        if self._context.logger is not None:
            self._context.logger.info("WavesPlugin descarregado.")

    def get_manufacturer(self) -> str:
        return self.manufacturer

    def get_plugin_name(self) -> str:
        return self.plugin_name

    def get_plugin_version(self) -> str:
        return self.version
