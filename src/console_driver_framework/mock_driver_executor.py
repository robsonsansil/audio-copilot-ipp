"""
Audio Copilot

I-110.10 — MockDriverExecutor

Responsável por executar operações relacionadas ao Mock Driver
utilizando o MockDriverManager.

Nesta etapa (I-110.10), o MockDriverExecutor apenas delega a
operação ao MockDriverManager.

Nenhum Driver real é carregado, nenhuma comunicação com consoles
digitais é realizada e nenhuma regra de negócio é executada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.mock_driver import MockDriver
from src.console_driver_framework.mock_driver_manager import (
    MockDriverManager,
)
from src.console_driver_framework.mock_driver_result import (
    MockDriverResult,
)


class MockDriverExecutor:
    """
    Executor responsável pelas operações do Mock Driver.

    Responsabilidades
    -----------------
    - Receber uma instância de MockDriver.
    - Delegar a operação ao MockDriverManager.
    - Não carregar Drivers reais.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        mock_driver_manager: MockDriverManager,
    ) -> None:
        """
        Inicializa o MockDriverExecutor.

        Args
        ----
        mock_driver_manager:
            Gerenciador responsável pelas operações do Mock Driver.
        """
        self._mock_driver_manager = mock_driver_manager

    def execute(
        self,
        driver: MockDriver,
    ) -> MockDriverResult:
        """
        Executa a operação do Mock Driver.

        Nesta etapa (I-110.10), a execução consiste apenas em
        delegar a operação ao MockDriverManager.

        Args
        ----
        driver:
            Instância de MockDriver.

        Returns
        -------
        MockDriverResult
            Resultado da operação.
        """
        return self._mock_driver_manager.initialize(driver)

    def __repr__(self) -> str:
        """
        Representação textual do MockDriverExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._mock_driver_manager.__class__.__name__})"
        )
