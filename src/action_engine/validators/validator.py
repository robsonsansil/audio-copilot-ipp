"""
Audio Copilot
Action Engine - Validator

M2.7 — Validators

Define a classe base oficial para todos os Validators do
Action Engine.

Todos os Validators especializados deverão herdar desta classe.

Cada Validator é responsável por validar um único aspecto de um
ActionPlan antes que ele seja aprovado pelo Safety Engine.

Este módulo define exclusivamente a interface pública obrigatória
dos Validators.

Nenhuma regra de negócio deverá ser implementada nesta classe.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult


class Validator(ABC):
    """
    Classe base oficial para todos os Validators.

    Cada Validator executa uma única responsabilidade de validação.

    O conjunto de Validators será coordenado pelo ValidatorManager,
    responsável por consolidar seus resultados antes da decisão final
    do Safety Engine.

    Fluxo arquitetural:

        ActionPlan
             ↓
      ValidatorManager
             ↓
          Validator
             ↓
     ValidationResult
             ↓
        Safety Engine
             ↓
        SafetyResult

    Os Validators nunca executam Actions, nunca comunicam-se com a
    console e nunca tomam decisões finais sobre a execução.
    """

    @abstractmethod
    def supports(self, plan: ActionPlan) -> bool:
        """
        Informa se este Validator deve validar o ActionPlan.

        Parameters
        ----------
        plan:
            Plano de execução a ser analisado.

        Returns
        -------
        bool
            True quando este Validator for aplicável ao plano.
        """
        raise NotImplementedError

    @abstractmethod
    def validate(self, plan: ActionPlan) -> ValidationResult:
        """
        Executa a validação do ActionPlan.

        Parameters
        ----------
        plan:
            Plano de execução a ser validado.

        Returns
        -------
        ValidationResult
            Resultado produzido pela validação.

        Raises
        ------
        ValidatorError
            Caso ocorra alguma falha inesperada durante a validação.
        """
        raise NotImplementedError

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do Validator.
        """
        return f"{self.__class__.__name__}()"

