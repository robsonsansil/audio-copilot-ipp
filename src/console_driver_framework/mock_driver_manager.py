"""
Audio Copilot

I-110.10 — MockDriverManager

Responsável por gerenciar o ciclo de vida das operações do
Mock Driver do Console Driver Framework.

Nesta etapa (I-110.10), o gerenciamento é realizado apenas em memória.
Nenhum Driver real é carregado, nenhuma comunicação com consoles
digitais é realizada e nenhuma operação é executada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.mock_driver import MockDriver
from src.console_driver_framework.mock_driver_exception import (
    InvalidMockDriverError,
)
from src.console_driver_framework.mock_driver_result import (
    MockDriverResult,
)


class MockDriverManager:
    """
    Gerenciador responsável pelo ciclo de vida do Mock Driver.

    Responsabilidades
    -----------------
    - Validar o MockDriver recebido.
    - Simular a inicialização de um Driver.
    - Não carregar Drivers reais.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def initialize(
        self,
        driver: MockDriver,
    ) -> MockDriverResult:
        """
        Inicializa um Mock Driver.

        Nesta etapa (I-110.10), nenhuma inicialização real é
        realizada. A operação é apenas simulada.

        Args:
            driver:
                Instância de MockDriver.

        Returns:
            MockDriverResult indicando o resultado da operação.

        Raises:
            InvalidMockDriverError:
                Caso o MockDriver informado seja inexistente.
        """
        if driver is None:
            raise InvalidMockDriverError(
                "MockDriver cannot be None."
            )

        return MockDriverResult(
            success=True,
            message="MockDriver initialized successfully.",
            driver_id=driver.id,
        )

    def __repr__(self) -> str:
        """
        Representação textual do MockDriverManager.
        """
        return f"{self.__class__.__name__}()"
