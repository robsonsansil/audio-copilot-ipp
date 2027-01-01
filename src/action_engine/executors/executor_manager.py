"""
Audio Copilot

M2.2 — ExecutorManager

Responsável por localizar o Executor apropriado para uma Action.

O ExecutorManager mantém o registro dos Executors disponíveis e
seleciona aquele capaz de executar a Action recebida.

Nesta etapa (M2.2) o gerenciamento é realizado em memória e não há
integração com o Console Driver Framework.

Autor: Audio Copilot
"""

from __future__ import annotations

from collections.abc import Iterable

from src.action_engine.executors.executor import Executor
from src.action_engine.executors.executor_exception import (
    ExecutorNotFoundError,
)
from src.action_engine.models.action import Action


class ExecutorManager:
    """
    Gerencia os Executors registrados.

    Responsabilidades
    -----------------
    - Manter a lista de Executors disponíveis.
    - Localizar o Executor compatível com uma Action.
    - Não executar ações.
    - Não validar regras de negócio.
    """

    def __init__(self, executors: Iterable[Executor]) -> None:
        """
        Inicializa o gerenciador.

        Args:
            executors:
                Coleção de Executors disponíveis.
        """
        self._executors = list(executors)

    def get_executor(self, action: Action) -> Executor:
        """
        Retorna o Executor compatível com a Action.

        Args:
            action:
                Ação para a qual se deseja localizar um Executor.

        Returns:
            Executor compatível.

        Raises:
            ExecutorNotFoundError:
                Caso nenhum Executor suporte a Action.
        """
        for executor in self._executors:
            if executor.supports(action):
                return executor

        raise ExecutorNotFoundError(
            f"No executor found for action type '{action.type}'."
        )

    def __len__(self) -> int:
        """
        Retorna a quantidade de Executors registrados.
        """
        return len(self._executors)

    def __repr__(self) -> str:
        """
        Representação textual do ExecutorManager.
        """
        return (
            f"{self.__class__.__name__}"
            f"(executors={len(self._executors)})"
        )

