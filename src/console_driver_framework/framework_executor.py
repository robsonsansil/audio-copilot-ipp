"""
Audio Copilot

I-110.1 — FrameworkExecutor

Responsável por inicializar o Console Driver Framework utilizando o
FrameworkManager.

Nesta etapa (I-110.1), a inicialização é apenas simulada. O
FrameworkExecutor delegará a operação ao FrameworkManager e retornará
o resultado da inicialização do Framework.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.framework import Framework
from src.console_driver_framework.framework_manager import (
    FrameworkManager,
)
from src.console_driver_framework.framework_result import (
    FrameworkResult,
)


class FrameworkExecutor:
    """
    Executor responsável pela inicialização do Framework.

    Responsabilidades
    -----------------
    - Receber uma instância do Framework.
    - Delegar a inicialização ao FrameworkManager.
    - Não validar regras de negócio.
    - Não carregar plugins.
    - Não acessar consoles digitais.
    """

    def __init__(
        self,
        framework_manager: FrameworkManager,
    ) -> None:
        """
        Inicializa o FrameworkExecutor.

        Args:
            framework_manager:
                Gerenciador responsável pela inicialização do
                Console Driver Framework.
        """
        self._framework_manager = framework_manager

    def execute(
        self,
        framework: Framework,
    ) -> FrameworkResult:
        """
        Inicializa o Console Driver Framework.

        Nesta etapa (I-110.1), a execução consiste apenas em delegar
        a operação ao FrameworkManager.

        Args:
            framework:
                Instância do Framework.

        Returns:
            FrameworkResult contendo o resultado da operação.
        """
        return self._framework_manager.initialize(framework)

    def __repr__(self) -> str:
        """
        Representação textual do FrameworkExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._framework_manager.__class__.__name__})"
        )

