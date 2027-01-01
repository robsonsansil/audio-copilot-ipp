"""
Audio Copilot

I-110.1 — FrameworkManager

Testes da classe FrameworkManager.

Valida o gerenciamento do ciclo de vida do Console Driver Framework.

Nesta etapa (I-110.1), o gerenciamento ocorre apenas em memória,
garantindo a validação da instância do Framework e a simulação da
inicialização do núcleo do Framework.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.framework import Framework
from src.console_driver_framework.framework_exception import (
    InvalidFrameworkError,
)
from src.console_driver_framework.framework_manager import (
    FrameworkManager,
)
from src.console_driver_framework.framework_result import (
    FrameworkResult,
)


class TestFrameworkManager:
    """
    Testes da classe FrameworkManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve retornar um FrameworkResult indicando sucesso.
        """
        manager = FrameworkManager()

        framework = Framework(
            name="Console Driver Framework",
            version="1.0.0",
        )

        result = manager.initialize(framework)

        assert isinstance(result, FrameworkResult)
        assert result.success is True
        assert result.framework_id == framework.id
        assert result.message == (
            "Framework initialized successfully."
        )

    def test_initialize_none_raises_invalid_framework_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidFrameworkError quando o Framework for None.
        """
        manager = FrameworkManager()

        with pytest.raises(InvalidFrameworkError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        manager = FrameworkManager()

        assert repr(manager) == "FrameworkManager()"


