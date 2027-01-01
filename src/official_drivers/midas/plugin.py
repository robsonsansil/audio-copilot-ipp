"""
Audio Copilot

Official Driver Plugin
Midas

Plugin principal da Midas.
"""

from .metadata import MIDAS_METADATA, MidasMetadata


class MidasPlugin:
    """
    Plugin Oficial da Midas.

    Responsável por registrar o fabricante junto ao
    Console Driver Framework.

    A implementação das famílias (M32 e Heritage)
    será adicionada nas próximas etapas do I-112.
    """

    def __init__(
        self,
        metadata: MidasMetadata | None = None,
    ) -> None:
        """
        Cria uma nova instância do plugin.
        """

        self._metadata = metadata or MIDAS_METADATA
        self._loaded = False
        self._started = False

    @property
    def metadata(self) -> MidasMetadata:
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
    def plugin_name(self) -> str:
        """
        Nome do plugin.
        """
        return self._metadata.plugin_name

    @property
    def name(self) -> str:
        """
        Nome do plugin.

        Alias mantido por compatibilidade com o
        Console Driver Framework e os testes.
        """
        return self.plugin_name

    @property
    def manufacturer(self) -> str:
        """
        Fabricante suportado pelo plugin.
        """
        return self._metadata.manufacturer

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
    def contract_version(self) -> int:
        """
        Versão do contrato suportado pelo plugin.
        """
        return self._metadata.contract_version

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

    @property
    def loaded(self) -> bool:
        """
        Indica se o plugin está carregado.
        """
        return self._loaded

    @property
    def started(self) -> bool:
        """
        Indica se o plugin está em execução.
        """
        return self._started

    @property
    def is_loaded(self) -> bool:
        """
        Alias para loaded.
        """
        return self.loaded

    @property
    def is_started(self) -> bool:
        """
        Alias para started.
        """
        return self.started

    def load(self) -> None:
        """
        Carrega o plugin.
        """
        self._loaded = True

    def unload(self) -> None:
        """
        Descarrega o plugin.
        """
        self._started = False
        self._loaded = False

    def start(self) -> None:
        """
        Inicia o plugin.
        """
        if self._loaded:
            self._started = True

    def stop(self) -> None:
        """
        Interrompe o plugin.
        """
        self._started = False

    def initialize(self) -> None:
        """
        Inicializa o plugin.
        """
        self.load()

    def shutdown(self) -> None:
        """
        Finaliza o plugin.
        """
        self.stop()
        self.unload()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"plugin_id='{self.plugin_id}', "
            f"name='{self.name}', "
            f"version='{self.version}', "
            f"loaded={self.loaded}, "
            f"started={self.started})"
        )
