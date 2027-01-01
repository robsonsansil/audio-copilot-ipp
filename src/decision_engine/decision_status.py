"""
decision_status.py

Define os possíveis estados de uma decisão produzida pelo Decision
Engine.

O status indica o resultado do processo de tomada de decisão, sem
representar sucesso ou falha da execução da ação. A execução ocorrerá
posteriormente por outros módulos da plataforma.
"""

from __future__ import annotations

from enum import Enum


class DecisionStatus(str, Enum):
    """
    Estados possíveis de uma decisão.
    """

    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"

    @property
    def is_success(self) -> bool:
        """
        Retorna True quando a decisão foi produzida com sucesso.
        """
        return self is DecisionStatus.SUCCESS

    @property
    def is_failure(self) -> bool:
        """
        Retorna True quando a decisão falhou.
        """
        return self is DecisionStatus.FAILURE

    def __str__(self) -> str:
        return self.value

