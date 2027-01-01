"""
==========================================================
Audio Copilot 

validation_issue.py

Modelo de um problema identificado pelo Validador.

Representa uma ocorrência encontrada durante a
validação de uma configuração da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from ai.enums.validation_severity import ValidationSeverity


@dataclass(slots=True)
class ValidationIssue:
    """
    Representa um problema identificado durante
    uma validação.

    Cada instância corresponde a uma única ocorrência
    encontrada por um validador.
    """

    validator: str

    severity: ValidationSeverity

    problem: str

    explanation: str

    suggestion: str

    channel: str | None = None

    parameter: str | None = None

    value: object | None = None

    expected: object | None = None

    def to_dict(self) -> dict:
        """
        Converte o objeto para um dicionário.
        """

        return {
            "validator": self.validator,
            "severity": self.severity.value,
            "problem": self.problem,
            "explanation": self.explanation,
            "suggestion": self.suggestion,
            "channel": self.channel,
            "parameter": self.parameter,
            "value": self.value,
            "expected": self.expected,
        }

    @property
    def has_channel(self) -> bool:
        """
        Indica se o problema está associado
        a um canal específico.
        """

        return self.channel is not None

    @property
    def has_parameter(self) -> bool:
        """
        Indica se o problema está associado
        a um parâmetro específico.
        """

        return self.parameter is not None

    def __str__(self) -> str:
        """
        Representação textual do problema.
        """

        texto = f"[{self.severity.label}] {self.problem}"

        if self.channel:
            texto += f" (Canal: {self.channel})"

        if self.parameter:
            texto += f" [{self.parameter}]"

        return texto


