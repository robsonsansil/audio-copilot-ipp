"""Plugin oficial da DiGiCo baseado em NetworkDriverPlugin (load/unload)."""

from official_driver_framework import OfficialConnectionInfo, PluginContext
from official_driver_framework.templates.network_plugin import NetworkDriverPlugin

from .metadata import DIGICO_METADATA, DiGiCoMetadata


class DiGiCoPlugin(NetworkDriverPlugin):
    def __init__(
        self,
        metadata: DiGiCoMetadata | None = None,
        context: PluginContext | None = None,
        connection: OfficialConnectionInfo | None = None,
    ) -> None:
        super().__init__(metadata=metadata or DIGICO_METADATA, context=context, connection=connection)

    def _do_load(self) -> None:
        if self._context.logger is not None:
            self._context.logger.info("DiGiCoPlugin carregado.")

    def _do_unload(self) -> None:
        if self._context.logger is not None:
            self._context.logger.info("DiGiCoPlugin descarregado.")

    def get_manufacturer(self) -> str:
        return self.manufacturer

    def get_plugin_name(self) -> str:
        return self.plugin_name

    def get_plugin_version(self) -> str:
        return self.version
