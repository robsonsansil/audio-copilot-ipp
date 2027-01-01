"""
Audio Copilot

I-110.2 — PluginManager

Responsável por gerenciar o ciclo de vida dos Console Driver Plugins.

Nesta etapa (I-110.2), o gerenciamento é realizado apenas em memória.
Não há carregamento dinâmico de plugins, descoberta de consoles,
abertura de conexões ou comunicação com equipamentos externos.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.plugin_contract import (
    PluginContract,
)
from src.console_driver_framework.plugin_exception import (
    InvalidPluginError,
)
from src.console_driver_framework.plugin_result import (
    PluginResult,
)


class PluginManager:
    """
    Gerenciador responsável pelo ciclo de vida dos plugins.

    Responsabilidades
    -----------------
    - Validar o plugin recebido.
    - Simular a inicialização do plugin.
    - Não carregar plugins dinamicamente.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def initialize(
        self,
        plugin: PluginContract,
    ) -> PluginResult:
        """
        Inicializa um Console Driver Plugin.

        Nesta etapa (I-110.2), nenhuma inicialização real é realizada.
        A operação é apenas simulada.

        Args:
            plugin:
                Instância de um Console Driver Plugin.

        Returns:
            PluginResult indicando o resultado da operação.

        Raises:
            InvalidPluginError:
                Caso o plugin informado seja inexistente.
        """
        if plugin is None:
            raise InvalidPluginError(
                "Plugin cannot be None."
            )

        return PluginResult(
            success=True,
            message="Plugin initialized successfully.",
            plugin_id=plugin.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do PluginManager.
        """
        return f"{self.__class__.__name__}()"

