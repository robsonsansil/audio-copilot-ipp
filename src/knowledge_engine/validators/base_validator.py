"""
Audio Copilot
Knowledge Engine

Base Validator

Classe base para todos os validadores do Knowledge Engine.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from knowledge_engine.validators.validation_result import ValidationResult


class BaseValidator(ABC):
    """
    Classe base para todos os validadores.

    Cada validador recebe um arquivo (ou objeto) e retorna um
    ValidationResult contendo todos os erros encontrados.

    Nenhuma exceção deve ser lançada durante a validação; todos os
    problemas devem ser registrados no ValidationResult.
    """

    def __init__(self) -> None:
        self._result = ValidationResult()

    @property
    def result(self) -> ValidationResult:
        """
        Retorna o resultado da validação.
        """
        return self._result

    def reset(self) -> None:
        """
        Reinicia o resultado da validação.
        """
        self._result = ValidationResult()

    @abstractmethod
    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Executa a validação.

        Parameters
        ----------
        source:
            Arquivo JSON ou estrutura já carregada.

        Returns
        -------
        ValidationResult
            Resultado completo da validação.
        """
        raise NotImplementedError

    @property
    def name(self) -> str:
        """
        Nome do validador.
        """
        return self.__class__.__name__

    def __str__(self) -> str:
        """
        Representação textual do validador.
        """
        return self.name

