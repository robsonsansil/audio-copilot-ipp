"""
Audio Copilot

I-110.2 — PluginExecutor

Responsável por executar operações relacionadas aos Plugin Contracts
utilizando o PluginManager.

Nesta etapa (I-110.2), o PluginExecutor apenas delega a inicialização
do Plugin Contract ao PluginManager.

Nenhum plugin é carregado, nenhuma console é descoberta e nenhuma
conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.plugin_contract import (
    PluginContract,
)
from src.console_driver_framework.plugin_manager import (
    PluginManager,
)
from src.console_driver_framework.plugin_result import (
    PluginResult,
)


class PluginExecutor:
    """
    Executor responsável pelas operações do Plugin Contract.

    Responsabilidades
    -----------------
    - Receber um Plugin Contract.
    - Delegar a inicialização ao PluginManager.
    - Não carregar plugins.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        plugin_manager: PluginManager,
    ) -> None:
        """
        Inicializa o PluginExecutor.

        Args
        ----
        plugin_manager:
            Gerenciador responsável pelas operações dos Plugin
            Contracts.
        """
        self._plugin_manager = plugin_manager

    def execute(
        self,
        plugin: PluginContract,
    ) -> PluginResult:
        """
        Executa a operação do Plugin Contract.

        Nesta etapa (I-110.2), a execução consiste apenas em delegar
        a operação ao PluginManager.

        Args
        ----
        plugin:
            Instância do Plugin Contract.

        Returns
        -------
        PluginResult
            Resultado da operação.
        """
        return self._plugin_manager.initialize(plugin)

    def __repr__(self) -> str:
        """
        Representação textual do PluginExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._plugin_manager.__class__.__name__})"
        )

