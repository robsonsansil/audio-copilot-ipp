"""
Audio Copilot 
Base Checklist Rule

Classe base para todas as regras do Checklist Inteligente.
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Any

from audio.mixer import Mixer
from checklist.item import ChecklistItem
from checklist.level import ChecklistLevel
from checklist.result import ChecklistResult
from checklist.rule import ChecklistRule


class BaseRule(ChecklistRule):
    """
    Classe base para implementação das regras do checklist.
    """

    def __init__(self) -> None:
        self._context: Mixer | None = None
        self._result: ChecklistResult | None = None

    @property
    def name(self) -> str:
        """
        Nome da regra.

        Por padrão utiliza o nome da classe.
        """
        return self.__class__.__name__

    def execute(
        self,
        mixer: Mixer,
        result: ChecklistResult,
    ) -> None:
        """
        Executa a regra.
        """
        self._context = mixer
        self._result = result

        self.validate()

    @abstractmethod
    def validate(self) -> None:
        """
        Implementação da validação da regra.
        """
        raise NotImplementedError

    def add_success(
        self,
        title: str,
        description: str,
        recommendation: str | None = None,
        channel: int | None = None,
    ) -> None:
        self._add(
            ChecklistLevel.SUCCESS,
            title,
            description,
            recommendation,
            channel,
        )

    def add_info(
        self,
        title: str,
        description: str,
        recommendation: str | None = None,
        channel: int | None = None,
    ) -> None:
        self._add(
            ChecklistLevel.INFO,
            title,
            description,
            recommendation,
            channel,
        )

    def add_warning(
        self,
        title: str,
        description: str,
        recommendation: str | None = None,
        channel: int | None = None,
    ) -> None:
        self._add(
            ChecklistLevel.WARNING,
            title,
            description,
            recommendation,
            channel,
        )

    def add_error(
        self,
        title: str,
        description: str,
        recommendation: str | None = None,
        channel: int | None = None,
    ) -> None:
        self._add(
            ChecklistLevel.ERROR,
            title,
            description,
            recommendation,
            channel,
        )

    def _add(
        self,
        level: ChecklistLevel,
        title: str,
        description: str,
        recommendation: str | None,
        channel: int | None,
    ) -> None:
        """
        Adiciona um item ao resultado do checklist.
        """
        if self._result is None:
            raise RuntimeError(
                "A regra ainda não foi executada."
            )

        self._result.add(
            ChecklistItem(
                level=level,
                title=title,
                description=description,
                recommendation=recommendation,
                channel=channel,
                rule=self.name,
            )
        )

    @property
    def context(self) -> Mixer:
        """
        Retorna a mesa de som em validação.
        """
        if self._context is None:
            raise RuntimeError(
                "Contexto não disponível."
            )

        return self._context

    @property
    def result(self) -> ChecklistResult:
        """
        Retorna o resultado atual da execução.
        """
        if self._result is None:
            raise RuntimeError(
                "Resultado não disponível."
            )

        return self._result

    @property
    def channels(self):
        """
        Retorna os canais da mesa atual.
        """
        return getattr(self.context, "channels", [])


