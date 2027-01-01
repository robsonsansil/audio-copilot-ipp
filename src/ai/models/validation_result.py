"""
==========================================================
Audio Copilot 

validation_result.py

Resultado da execução do Validador.

Agrupa todos os problemas encontrados durante
uma validação da configuração da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ai.enums.validation_severity import ValidationSeverity
from ai.models.validation_issue import ValidationIssue


@dataclass(slots=True)
class ValidationResult:
    """
    Resultado de uma validação.

    Contém todas as ocorrências encontradas pelos
    validadores executados.
    """

    issues: list[ValidationIssue] = field(default_factory=list)

    # ======================================================
    # Manipulação
    # ======================================================

    def add(
        self,
        issue: ValidationIssue,
    ) -> None:
        """
        Adiciona uma ocorrência ao resultado.
        """

        self.issues.append(issue)

    def extend(
        self,
        issues: list[ValidationIssue],
    ) -> None:
        """
        Adiciona várias ocorrências.
        """

        self.issues.extend(issues)

    def clear(self) -> None:
        """
        Remove todas as ocorrências.
        """

        self.issues.clear()

    # ======================================================
    # Informações gerais
    # ======================================================

    @property
    def total(self) -> int:
        """
        Quantidade total de ocorrências.
        """

        return len(self.issues)

    @property
    def is_valid(self) -> bool:
        """
        Indica se nenhuma ocorrência foi encontrada.
        """

        return self.total == 0

    @property
    def has_issues(self) -> bool:
        """
        Indica se existem ocorrências.
        """

        return self.total > 0

    @property
    def severity(self) -> ValidationSeverity:
        """
        Retorna a maior severidade encontrada.
        """

        return ValidationSeverity.highest(
            [
                issue.severity
                for issue in self.issues
            ]
        )

    # ======================================================
    # Consultas
    # ======================================================

    def by_severity(
        self,
        severity: ValidationSeverity,
    ) -> list[ValidationIssue]:
        """
        Retorna todas as ocorrências de uma severidade.
        """

        return [
            issue
            for issue in self.issues
            if issue.severity == severity
        ]

    def by_validator(
        self,
        validator: str,
    ) -> list[ValidationIssue]:
        """
        Retorna todas as ocorrências produzidas por
        um determinado validador.
        """

        return [
            issue
            for issue in self.issues
            if issue.validator == validator
        ]

    # ======================================================
    # Estatísticas
    # ======================================================

    @property
    def info_count(self) -> int:
        return len(
            self.by_severity(
                ValidationSeverity.INFO
            )
        )

    @property
    def warning_count(self) -> int:
        return len(
            self.by_severity(
                ValidationSeverity.WARNING
            )
        )

    @property
    def error_count(self) -> int:
        return len(
            self.by_severity(
                ValidationSeverity.ERROR
            )
        )

    @property
    def critical_count(self) -> int:
        return len(
            self.by_severity(
                ValidationSeverity.CRITICAL
            )
        )

    # ======================================================
    # Exportação
    # ======================================================

    def to_dict(self) -> dict:
        """
        Converte o resultado para dicionário.
        """

        return {
            "valid": self.is_valid,
            "severity": self.severity.value,
            "total": self.total,
            "info": self.info_count,
            "warnings": self.warning_count,
            "errors": self.error_count,
            "critical": self.critical_count,
            "issues": [
                issue.to_dict()
                for issue in self.issues
            ],
        }

    def __len__(self) -> int:
        """
        Permite utilizar len(resultado).
        """

        return self.total

    def __iter__(self):
        """
        Permite iterar diretamente sobre as ocorrências.
        """

        return iter(self.issues)


