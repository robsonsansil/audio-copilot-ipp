"""
Audio Copilot

I-110.6 — DiscoveryExecutor

Responsável por executar operações relacionadas ao Discovery
utilizando o DiscoveryManager.

Nesta etapa (I-110.6), o DiscoveryExecutor apenas delega a operação
ao DiscoveryManager.

Nenhuma descoberta real de consoles digitais é realizada, nenhuma
varredura de rede é executada e nenhuma comunicação externa é
estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.discovery import Discovery
from src.console_driver_framework.discovery_manager import (
    DiscoveryManager,
)
from src.console_driver_framework.discovery_result import (
    DiscoveryResult,
)


class DiscoveryExecutor:
    """
    Executor responsável pelas operações de Discovery.

    Responsabilidades
    -----------------
    - Receber uma instância de Discovery.
    - Delegar a operação ao DiscoveryManager.
    - Não realizar descoberta de consoles.
    - Não acessar redes.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        discovery_manager: DiscoveryManager,
    ) -> None:
        """
        Inicializa o DiscoveryExecutor.

        Args
        ----
        discovery_manager:
            Gerenciador responsável pelas operações de Discovery.
        """
        self._discovery_manager = discovery_manager

    def execute(
        self,
        discovery: Discovery,
    ) -> DiscoveryResult:
        """
        Executa a operação de Discovery.

        Nesta etapa (I-110.6), a execução consiste apenas em delegar
        a operação ao DiscoveryManager.

        Args
        ----
        discovery:
            Instância de Discovery.

        Returns
        -------
        DiscoveryResult
            Resultado da operação.
        """
        return self._discovery_manager.initialize(discovery)

    def __repr__(self) -> str:
        """
        Representação textual do DiscoveryExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._discovery_manager.__class__.__name__})"
        )

