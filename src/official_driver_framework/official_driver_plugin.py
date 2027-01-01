"""
Audio Copilot

Official Driver Framework

Classe base para todos os Official Driver Plugins.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .connection_info import OfficialConnectionInfo
from .metadata import OfficialDriverMetadata
from .plugin_context import PluginContext


class OfficialDriverPlugin(ABC):
    """
    Classe base para todos os Official Driver Plugins.
    """

    def __init__(
        self,
        *,
        metadata: OfficialDriverMetadata,
        context: PluginContext | None = None,
        connection: OfficialConnectionInfo | None = None,
    ) -> None:
        self._metadata = metadata
        self._context = context or PluginContext.default()
        self._connection = connection

        self._loaded = False
        self._started = False

    # ------------------------------------------------------------------
    # Objetos internos
    # ------------------------------------------------------------------

    @property
    def metadata(self) -> OfficialDriverMetadata:
        """
        Retorna os metadados do plugin.
        """
        return self._metadata

    @property
    def context(self) -> PluginContext:
        """
        Retorna o contexto do plugin.
        """
        return self._context

    @property
    def connection(self) -> OfficialConnectionInfo | None:
        """
        Retorna as informações de conexão.
        """
        return self._connection

    # ------------------------------------------------------------------
    # Metadata
    # ------------------------------------------------------------------

    @property
    def plugin_id(self) -> str:
        return self.metadata.plugin_id

    @property
    def plugin_name(self) -> str:
        return self.metadata.plugin_name

    @property
    def name(self) -> str:
        """
        Alias legado para plugin_name.
        """
        return self.plugin_name

    @property
    def manufacturer(self) -> str:
        return self.metadata.manufacturer

    @property
    def version(self) -> str:
        return self.metadata.version

    @property
    def framework_version(self) -> str:
        return self.metadata.framework_version

    @property
    def contract_version(self) -> int:
        return self.metadata.contract_version

    @property
    def description(self) -> str:
        return self.metadata.description

    @property
    def website(self) -> str:
        return self.metadata.website

    @property
    def author(self) -> str:
        return self.metadata.author

    @property
    def license(self) -> str:
        return self.metadata.license

    @property
    def supported_families(self) -> tuple[str, ...]:
        return self.metadata.supported_families

    @property
    def supported_models(self) -> tuple[str, ...]:
        return self.metadata.supported_models

    @property
    def supported_protocols(self) -> tuple[str, ...]:
        return self.metadata.supported_protocols

    @property
    def default_port(self) -> int | None:
        return self.metadata.default_port

    @property
    def default_timeout(self) -> float:
        return self.metadata.default_timeout

    @property
    def default_protocol(self) -> str | None:
        return self.metadata.default_protocol

    @property
    def enabled(self) -> bool:
        return self.metadata.enabled

    @property
    def official(self) -> bool:
        return self.metadata.official

    # ------------------------------------------------------------------
    # Estado
    # ------------------------------------------------------------------

    @property
    def loaded(self) -> bool:
        """
        Indica se o plugin está carregado.
        """
        return self._loaded

    @property
    def started(self) -> bool:
        """
        Indica se o plugin está iniciado.
        """
        return self._started

    @property
    def is_loaded(self) -> bool:
        """
        Alias legado para loaded.
        """
        return self.loaded

    @property
    def is_started(self) -> bool:
        """
        Alias legado para started.
        """
        return self.started

    # ------------------------------------------------------------------
    # Ciclo de vida
    # ------------------------------------------------------------------

    def load(self) -> None:
        """
        Carrega o plugin.
        """
        if self.loaded:
            return

        self._validate_load()
        self._do_load()

        self._loaded = True

    def unload(self) -> None:
        """
        Descarrega o plugin.
        """
        if not self.loaded:
            return

        self.stop()
        self._do_unload()

        self._loaded = False

    def start(self) -> None:
        """
        Inicia o plugin.
        """
        if not self.loaded:
            return

        self._started = True

    def stop(self) -> None:
        """
        Interrompe o plugin.
        """
        self._started = False

    def initialize(self) -> None:
        """
        Alias para load().
        """
        self.load()

    def shutdown(self) -> None:
        """
        Alias para unload().
        """
        self.unload()

    # ------------------------------------------------------------------
    # Hooks
    # ------------------------------------------------------------------

    def _validate_load(self) -> None:
        """
        Validação opcional executada antes do carregamento.
        """

    @abstractmethod
    def _do_load(self) -> None:
        """
        Executa o carregamento específico do plugin.
        """

    @abstractmethod
    def _do_unload(self) -> None:
        """
        Executa o descarregamento específico do plugin.
        """

    # ------------------------------------------------------------------
    # Representação
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"plugin_id={self.plugin_id!r}, "
            f"plugin_name={self.plugin_name!r}, "
            f"manufacturer={self.manufacturer!r}, "
            f"version={self.version!r}, "
            f"loaded={self.loaded!r}, "
            f"started={self.started!r})"
        )


__all__ = [
    "OfficialDriverPlugin",
]

