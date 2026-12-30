"""Plugin oficial da Duonn baseado em NetworkDriverPlugin (load/unload)."""

from official_driver_framework import OfficialConnectionInfo, PluginContext
from official_driver_framework.templates.network_plugin import NetworkDriverPlugin

from .constants import DEFAULT_PORT, DEFAULT_PROTOCOL, DEFAULT_TIMEOUT
from .metadata import DUONN_METADATA, DuonnMetadata


class DuonnPlugin(NetworkDriverPlugin):
    """Ponto de entrada canônico do driver oficial da Duonn."""

    def __init__(
        self,
        metadata: DuonnMetadata | None = None,
        context: PluginContext | None = None,
        connection: OfficialConnectionInfo | None = None,
    ) -> None:
        super().__init__(
            metadata=metadata or DUONN_METADATA,
            context=context,
            connection=connection,
        )

    def _do_load(self) -> None:
        if self._context.logger is not None:
            self._context.logger.info(
                "DuonnPlugin carregado (protocolo=%s, porta=%s, timeout=%s)",
                DEFAULT_PROTOCOL,
                DEFAULT_PORT,
                DEFAULT_TIMEOUT,
            )

    def _do_unload(self) -> None:
        if self._context.logger is not None:
            self._context.logger.info("DuonnPlugin descarregado.")

    def get_manufacturer(self) -> str:
        return self.manufacturer

    def get_plugin_name(self) -> str:
        return self.plugin_name

    def get_plugin_version(self) -> str:
        return self.version
