"""
Audio Copilot

I-110.3 — RegistryExecutor

Responsável por executar operações relacionadas ao Plugin Registry
utilizando o RegistryManager.

Nesta etapa (I-110.3), o RegistryExecutor apenas delega a operação
ao RegistryManager.

Nenhuma entrada é persistida, nenhum plugin é carregado, nenhuma
console é descoberta e nenhuma conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.registry_entry import (
    RegistryEntry,
)
from src.console_driver_framework.registry_manager import (
    RegistryManager,
)
from src.console_driver_framework.registry_result import (
    RegistryResult,
)


class RegistryExecutor:
    """
    Executor responsável pelas operações do Plugin Registry.

    Responsabilidades
    -----------------
    - Receber uma RegistryEntry.
    - Delegar a operação ao RegistryManager.
    - Não persistir registros.
    - Não carregar plugins.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        registry_manager: RegistryManager,
    ) -> None:
        """
        Inicializa o RegistryExecutor.

        Args
        ----
        registry_manager:
            Gerenciador responsável pelas operações do
            Plugin Registry.
        """
        self._registry_manager = registry_manager

    def execute(
        self,
        entry: RegistryEntry,
    ) -> RegistryResult:
        """
        Executa a operação do Plugin Registry.

        Nesta etapa (I-110.3), a execução consiste apenas em delegar
        a operação ao RegistryManager.

        Args
        ----
        entry:
            Instância de RegistryEntry.

        Returns
        -------
        RegistryResult
            Resultado da operação.
        """
        return self._registry_manager.initialize(entry)

    def __repr__(self) -> str:
        """
        Representação textual do RegistryExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._registry_manager.__class__.__name__})"
        )

