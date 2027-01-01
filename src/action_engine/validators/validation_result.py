"""
Audio Copilot
Action Engine - ValidationResult

M2.7 — Validators

Representa o resultado produzido por um Validator.

Cada Validator executa uma única verificação sobre um ActionPlan e
produz um ValidationResult.

O ValidationResult é posteriormente consolidado pelo ValidatorManager,
permitindo ao Safety Engine decidir se o plano poderá ou não seguir
para execução.

Este módulo contém exclusivamente um objeto de dados (DTO).

Nenhuma lógica de negócio, validação ou tomada de decisão deverá ser
implementada neste módulo.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ValidationResult:
    """
    Resultado produzido por um Validator.

    Cada Validator executa uma única verificação e produz um
    ValidationResult.

    O ValidatorManager consolida diversos ValidationResults para formar
    o resultado final utilizado pelo Safety Engine.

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

    Attributes
    ----------
    success:
        Indica se a validação foi aprovada.

    validator:
        Nome do Validator responsável pela validação.

    message:
        Mensagem resumida descrevendo o resultado.

    code:
        Código padronizado da validação.

    severity:
        Nível de severidade do resultado.

        Exemplos:
            - INFO
            - WARNING
            - ERROR
            - CRITICAL

    details:
        Informações adicionais produzidas pelo Validator.
    """

    #: Indica se a validação foi aprovada.
    success: bool

    #: Nome do Validator responsável.
    validator: str

    #: Mensagem resumida.
    message: str

    #: Código padronizado da validação.
    code: str = ""

    #: Severidade da validação.
    severity: str = "INFO"

    #: Informações adicionais.
    details: Any | None = None

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do ValidationResult.
        """
        return (
            "ValidationResult("
            f"success={self.success!r}, "
            f"validator={self.validator!r}, "
            f"code={self.code!r}, "
            f"severity={self.severity!r})"
        )

