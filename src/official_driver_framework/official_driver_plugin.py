"""
Classe base canônica para todos os Official Driver Plugins.

Todos os plugins oficiais (MinimalDriverPlugin, NetworkDriverPlugin e
especializações de fabricantes) devem herdar desta classe.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .connection_info import OfficialConnectionInfo
from .metadata import OfficialDriverMetadata
from .plugin_context import PluginContext


class OfficialDriverPlugin(ABC):
    """
    Classe base para todos os Official Driver Plugins.

    Ela encapsula metadados, contexto de execução e
    (opcionalmente) informações de conexão.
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

    # ------------------------------------------------------------------
    # Propriedades canônicas
    # ------------------------------------------------------------------

    @property
    def metadata(self) -> OfficialDriverMetadata:
        """Metadados do plugin."""
        return self._metadata

    @property
    def context(self) -> PluginContext:
        """Contexto de execução."""
        return self._context

    @property
    def connection(self) -> OfficialConnectionInfo | None:
        """Informações de conexão."""
        return self._connection

    @property
    def loaded(self) -> bool:
        """Indica se o plugin está carregado."""
        return self._loaded

    @property
    def enabled(self) -> bool:
        """
        Indica se o plugin está habilitado.

        Atualmente todos os Official Driver Plugins
        descobertos pelo framework são considerados
        habilitados.
        """
        return True

    @property
    def official(self) -> bool:
        """
        Indica que este plugin pertence ao
        Official Driver Framework.
        """
        return True

    # ------------------------------------------------------------------
    # Atalhos para Metadata
    # ------------------------------------------------------------------

    @property
    def manufacturer(self) -> str:
        return self._metadata.manufacturer

    @property
    def plugin_id(self) -> str:
        return self._metadata.plugin_id

    @property
    def plugin_name(self) -> str:
        return self._metadata.plugin_name

    # ------------------------------------------------------------------
    # Aliases legados
    # ------------------------------------------------------------------

    @property
    def name(self) -> str:
        """
        Alias legado para plugin_name.
        """
        return self.plugin_name

    @property
    def version(self) -> str:
        return self._metadata.version

    @property
    def framework_version(self) -> str:
        return self._metadata.framework_version

    @property
    def contract_version(self) -> int:
        return self._metadata.contract_version

    @property
    def supported_families(self) -> tuple[str, ...]:
        return self._metadata.supported_families

    @property
    def supported_models(self) -> tuple[str, ...]:
        return self._metadata.supported_models

    @property
    def supported_protocols(self) -> tuple[str, ...]:
        return self._metadata.supported_protocols

    @property
    def default_port(self) -> int | None:
        return self._metadata.default_port

    @property
    def default_timeout(self) -> float:
        return self._metadata.default_timeout

    @property
    def default_protocol(self) -> str | None:
        return self._metadata.default_protocol

    # ------------------------------------------------------------------
    # Ciclo de vida
    # ------------------------------------------------------------------

    def load(self) -> None:
        """
        Carrega o plugin.

        Este método é idempotente.
        """
        if self._loaded:
            return

        self._validate_load()
        self._do_load()

        self._loaded = True

    def unload(self) -> None:
        """
        Descarrega o plugin.

        Este método é idempotente.
        """
        if not self._loaded:
            return

        self._do_unload()

        self._loaded = False

    # ------------------------------------------------------------------
    # Hooks
    # ------------------------------------------------------------------

    def _validate_load(self) -> None:
        """
        Validação opcional executada antes do carregamento.

        As subclasses podem sobrescrever este método.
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
    # Utilidades
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer={self.manufacturer!r}, "
            f"plugin={self.plugin_name!r}, "
            f"version={self.version!r}, "
            f"loaded={self.loaded!r})"
        )


__all__ = [
    "OfficialDriverPlugin",
]
