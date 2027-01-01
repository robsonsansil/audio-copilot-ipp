"""
Audio Copilot 
Checklist Rule

Define o contrato para todas as regras do Checklist Inteligente.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from checklist.result import ChecklistResult


class ChecklistRule(ABC):
    """
    Classe base para todas as regras do Checklist Inteligente.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Nome da regra.
        """
        raise NotImplementedError

    @property
    def enabled(self) -> bool:
        """
        Indica se a regra está habilitada.
        """
        return True

    @abstractmethod
    def execute(
        self,
        context: Any,
        result: ChecklistResult,
    ) -> None:
        """
        Executa a regra.

        Args:
            context:
                Objeto contendo os dados necessários para execução
                da regra (projeto, cena, mixer etc.).

            result:
                Resultado do checklist onde os itens encontrados
                deverão ser adicionados.
        """
        raise NotImplementedError


