"""
Audio Copilot

I-110.1 — FrameworkExecutor

Testes da classe FrameworkExecutor.

Valida a inicialização do Console Driver Framework por meio do
FrameworkManager.

Nesta etapa (I-110.1), o FrameworkExecutor apenas delega a operação
ao FrameworkManager, sem carregar plugins, estabelecer conexões ou
acessar consoles digitais.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.framework import Framework
from src.console_driver_framework.framework_executor import (
    FrameworkExecutor,
)
from src.console_driver_framework.framework_manager import (
    FrameworkManager,
)
from src.console_driver_framework.framework_result import (
    FrameworkResult,
)


class TestFrameworkExecutor:
    """
    Testes da classe FrameworkExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar um FrameworkResult indicando sucesso.
        """
        manager = FrameworkManager()
        executor = FrameworkExecutor(manager)

        framework = Framework(
            name="Console Driver Framework",
            version="1.0.0",
        )

        result = executor.execute(framework)

        assert isinstance(result, FrameworkResult)
        assert result.success is True
        assert result.framework_id == framework.id
        assert result.message == (
            "Framework initialized successfully."
        )

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o FrameworkManager para inicializar o Framework.
        """
        manager = FrameworkManager()
        executor = FrameworkExecutor(manager)

        framework = Framework(
            name="Console Driver Framework",
            version="1.0.0",
        )

        result = executor.execute(framework)

        assert result.framework_id == framework.id

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        manager = FrameworkManager()
        executor = FrameworkExecutor(manager)

        assert repr(executor) == (
            "FrameworkExecutor(manager=FrameworkManager)"
        )


