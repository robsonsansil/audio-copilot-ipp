"""
Audio Copilot

I-110.8 — CapabilityExecutor

Responsável por executar operações relacionadas às Capabilities
utilizando o CapabilityManager.

Nesta etapa (I-110.8), o CapabilityExecutor apenas delega a operação
ao CapabilityManager.

Nenhuma funcionalidade do Plugin é executada, nenhuma comunicação
com equipamentos externos é realizada e nenhuma regra de negócio é
aplicada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.capability import Capability
from src.console_driver_framework.capability_manager import (
    CapabilityManager,
)
from src.console_driver_framework.capability_result import (
    CapabilityResult,
)


class CapabilityExecutor:
    """
    Executor responsável pelas operações das Capabilities.

    Responsabilidades
    -----------------
    - Receber uma instância de Capability.
    - Delegar a operação ao CapabilityManager.
    - Não executar funcionalidades do Plugin.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        capability_manager: CapabilityManager,
    ) -> None:
        """
        Inicializa o CapabilityExecutor.

        Args
        ----
        capability_manager:
            Gerenciador responsável pelas operações das
            Capabilities.
        """
        self._capability_manager = capability_manager

    def execute(
        self,
        capability: Capability,
    ) -> CapabilityResult:
        """
        Executa a operação da Capability.

        Nesta etapa (I-110.8), a execução consiste apenas em delegar
        a operação ao CapabilityManager.

        Args
        ----
        capability:
            Instância de Capability.

        Returns
        -------
        CapabilityResult
            Resultado da operação.
        """
        return self._capability_manager.initialize(capability)

    def __repr__(self) -> str:
        """
        Representação textual do CapabilityExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._capability_manager.__class__.__name__})"
        )
