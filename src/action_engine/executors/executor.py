"""
Audio Copilot

M2.2 — Executor Base

Define o contrato oficial para todos os executores do Action Engine.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult


class Executor(ABC):
    """
    Classe base para todos os executores do Action Engine.

    Um Executor possui responsabilidade única:
    executar uma Action previamente validada.

    Nenhum Executor implementa regras de negócio,
    validações ou consultas à Knowledge API.
    """

    @abstractmethod
    def supports(self, action: Action) -> bool:
        """
        Informa se este Executor é capaz de executar
        a Action recebida.

        Parameters
        ----------
        action : Action
            A ação a ser analisada.

        Returns
        -------
        bool
            True caso este Executor suporte a Action.
        """
        raise NotImplementedError()

    @abstractmethod
    def execute(self, action: Action) -> ActionResult:
        """
        Executa uma Action previamente validada.

        Parameters
        ----------
        action : Action
            A ação a ser executada.

        Returns
        -------
        ActionResult
            Resultado da execução.
        """
        raise NotImplementedError()

    def __repr__(self) -> str:
        """
        Representação textual do Executor.
        """
        return f"{self.__class__.__name__}()"

