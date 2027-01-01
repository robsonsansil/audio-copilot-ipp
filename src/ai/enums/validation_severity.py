"""
==========================================================
Audio Copilot 

validation_severity.py

Níveis de severidade utilizados pelo Validador.

Define a criticidade dos problemas encontrados durante
a validação da configuração da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from enum import Enum


class ValidationSeverity(str, Enum):
    """
    Níveis de severidade das validações.

    NONE
        Nenhum problema encontrado.

    INFO
        Informação útil ao operador.

    WARNING
        Configuração válida, porém não recomendada.

    ERROR
        Configuração incorreta que pode comprometer
        a qualidade do áudio.

    CRITICAL
        Configuração crítica com alto risco de falha
        ou danos ao sistema.
    """

    NONE = "none"

    INFO = "info"

    WARNING = "warning"

    ERROR = "error"

    CRITICAL = "critical"

    @property
    def label(self) -> str:
        """
        Retorna uma descrição amigável da severidade.
        """

        return {
            ValidationSeverity.NONE: "Nenhum problema",
            ValidationSeverity.INFO: "Informação",
            ValidationSeverity.WARNING: "Aviso",
            ValidationSeverity.ERROR: "Erro",
            ValidationSeverity.CRITICAL: "Crítico",
        }[self]

    @property
    def level(self) -> int:
        """
        Retorna um valor numérico para comparação
        entre severidades.
        """

        return {
            ValidationSeverity.NONE: 0,
            ValidationSeverity.INFO: 1,
            ValidationSeverity.WARNING: 2,
            ValidationSeverity.ERROR: 3,
            ValidationSeverity.CRITICAL: 4,
        }[self]

    @property
    def is_problem(self) -> bool:
        """
        Indica se a severidade representa um problema.
        """

        return self.level >= ValidationSeverity.WARNING.level

    @classmethod
    def highest(
        cls,
        severities: list["ValidationSeverity"],
    ) -> "ValidationSeverity":
        """
        Retorna a maior severidade existente na lista.

        Caso a lista esteja vazia, retorna NONE.
        """

        if not severities:
            return cls.NONE

        return max(
            severities,
            key=lambda severity: severity.level,
        )


