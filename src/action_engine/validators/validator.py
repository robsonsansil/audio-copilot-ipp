"""
Audio Copilot IPP
Action Engine - M2.7 Validators

validator.py

Define a classe base oficial para todos os Validators do
Action Engine.

Todos os Validators especializados deverão herdar desta classe.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.action_engine.validators.validation_result import ValidationResult


class Validator(ABC):
    """
    Classe base oficial para todos os Validators.

    Cada Validator é responsável por validar um único aspecto
    de uma Action antes de sua execução.

    Esta classe define exclusivamente a interface pública
    obrigatória dos Validators.
    """

    @abstractmethod
    def supports(self, action: object) -> bool:
        """
        Informa se este Validator é aplicável à Action.

        Parameters
        ----------
        action:
            Action a ser analisada.

        Returns
        -------
        bool
            True caso este Validator deva validar a Action.
        """
        raise NotImplementedError

    @abstractmethod
    def validate(self, action: object) -> ValidationResult:
        """
        Executa a validação da Action.

        Parameters
        ----------
        action:
            Action a ser validada.

        Returns
        -------
        ValidationResult
            Resultado da validação.

        Raises
        ------
        ValidatorError
            Caso ocorra alguma falha durante a validação.
        """
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"