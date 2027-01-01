"""
Audio Copilot

I-110.9 — HealthExecutor

Responsável por executar operações relacionadas ao Health
utilizando o HealthManager.

Nesta etapa (I-110.9), o HealthExecutor apenas delega a operação
ao HealthManager.

Nenhum monitoramento contínuo é realizado, nenhum heartbeat é
executado e nenhuma comunicação com equipamentos externos é
estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.health import Health
from src.console_driver_framework.health_manager import (
    HealthManager,
)
from src.console_driver_framework.health_result import (
    HealthResult,
)


class HealthExecutor:
    """
    Executor responsável pelas operações de Health.

    Responsabilidades
    -----------------
    - Receber uma instância de Health.
    - Delegar a operação ao HealthManager.
    - Não executar monitoramento contínuo.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        health_manager: HealthManager,
    ) -> None:
        """
        Inicializa o HealthExecutor.

        Args
        ----
        health_manager:
            Gerenciador responsável pelas operações de Health.
        """
        self._health_manager = health_manager

    def execute(
        self,
        health: Health,
    ) -> HealthResult:
        """
        Executa a operação de Health.

        Nesta etapa (I-110.9), a execução consiste apenas em delegar
        a operação ao HealthManager.

        Args
        ----
        health:
            Instância de Health.

        Returns
        -------
        HealthResult
            Resultado da operação.
        """
        return self._health_manager.initialize(health)

    def __repr__(self) -> str:
        """
        Representação textual do HealthExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._health_manager.__class__.__name__})"
        )
