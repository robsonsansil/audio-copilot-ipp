"""
==========================================================
Audio Copilot 

base_validator.py

Classe base para todos os validadores.

Define a estrutura comum utilizada pelos validadores
do Audio Copilot .

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from ai.enums.validation_severity import ValidationSeverity
from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue


class BaseValidator(ABC):
    """
    Classe base dos validadores.

    Todos os validadores do sistema devem herdar
    desta classe.
    """

    @property
    def name(self) -> str:
        """
        Retorna o nome do validador.
        """

        return self.__class__.__name__

    # ======================================================
    # Interface pública
    # ======================================================

    @abstractmethod
    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa a validação de um canal.

        Parameters
        ----------
        channel:
            Canal que será analisado.

        Returns
        -------
        list[ValidationIssue]
            Lista de ocorrências encontradas.
        """

        raise NotImplementedError

    # ======================================================
    # Métodos auxiliares
    # ======================================================

    def ok(self) -> list[ValidationIssue]:
        """
        Retorna uma lista vazia.

        Facilita o retorno quando nenhuma ocorrência
        é encontrada.
        """

        return []

    def issue(
        self,
        *,
        severity: ValidationSeverity,
        problem: str,
        explanation: str,
        suggestion: str,
        channel: str | None = None,
        parameter: str | None = None,
        value=None,
        expected=None,
    ) -> ValidationIssue:
        """
        Cria uma ocorrência de validação.

        Este método padroniza a criação de
        ValidationIssue para todos os validadores.
        """

        return ValidationIssue(
            validator=self.name,
            severity=severity,
            problem=problem,
            explanation=explanation,
            suggestion=suggestion,
            channel=channel,
            parameter=parameter,
            value=value,
            expected=expected,
        )

    def info(
        self,
        *,
        problem: str,
        explanation: str,
        suggestion: str,
        channel: str | None = None,
        parameter: str | None = None,
        value=None,
        expected=None,
    ) -> ValidationIssue:
        """
        Cria uma ocorrência do tipo INFO.
        """

        return self.issue(
            severity=ValidationSeverity.INFO,
            problem=problem,
            explanation=explanation,
            suggestion=suggestion,
            channel=channel,
            parameter=parameter,
            value=value,
            expected=expected,
        )

    def warning(
        self,
        *,
        problem: str,
        explanation: str,
        suggestion: str,
        channel: str | None = None,
        parameter: str | None = None,
        value=None,
        expected=None,
    ) -> ValidationIssue:
        """
        Cria uma ocorrência do tipo WARNING.
        """

        return self.issue(
            severity=ValidationSeverity.WARNING,
            problem=problem,
            explanation=explanation,
            suggestion=suggestion,
            channel=channel,
            parameter=parameter,
            value=value,
            expected=expected,
        )

    def error(
        self,
        *,
        problem: str,
        explanation: str,
        suggestion: str,
        channel: str | None = None,
        parameter: str | None = None,
        value=None,
        expected=None,
    ) -> ValidationIssue:
        """
        Cria uma ocorrência do tipo ERROR.
        """

        return self.issue(
            severity=ValidationSeverity.ERROR,
            problem=problem,
            explanation=explanation,
            suggestion=suggestion,
            channel=channel,
            parameter=parameter,
            value=value,
            expected=expected,
        )

    def critical(
        self,
        *,
        problem: str,
        explanation: str,
        suggestion: str,
        channel: str | None = None,
        parameter: str | None = None,
        value=None,
        expected=None,
    ) -> ValidationIssue:
        """
        Cria uma ocorrência do tipo CRITICAL.
        """

        return self.issue(
            severity=ValidationSeverity.CRITICAL,
            problem=problem,
            explanation=explanation,
            suggestion=suggestion,
            channel=channel,
            parameter=parameter,
            value=value,
            expected=expected,
        )


