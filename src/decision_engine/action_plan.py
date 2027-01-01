"""
action_plan.py

Define um plano de ação produzido pelo Decision Engine.

Um ActionPlan representa uma única ação de alto nível que deverá ser
executada pelas camadas posteriores da plataforma.

Ele descreve:

- qual ação executar;
- qual sua prioridade;
- por que ela foi escolhida;
- quais parâmetros serão utilizados.

Esta classe é imutável e independente de qualquer fabricante.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .action import Action
from .decision_reason import DecisionReason
from .priority import Priority


@dataclass(frozen=True, slots=True)
class ActionPlan:
    """
    Representa uma ação produzida pelo Decision Engine.
    """

    action: Action
    priority: Priority
    reason: DecisionReason
    parameters: dict[str, Any] = field(default_factory=dict)

    @property
    def has_parameters(self) -> bool:
        """
        Indica se existem parâmetros associados.
        """
        return bool(self.parameters)

    def get_parameter(self, name: str, default: Any = None) -> Any:
        """
        Obtém um parâmetro pelo nome.
        """
        return self.parameters.get(name, default)

    def add_parameter(self, name: str, value: Any) -> "ActionPlan":
        """
        Retorna um novo ActionPlan contendo o parâmetro informado.

        Como a classe é imutável, uma nova instância é criada.
        """
        new_parameters = dict(self.parameters)
        new_parameters[name] = value

        return ActionPlan(
            action=self.action,
            priority=self.priority,
            reason=self.reason,
            parameters=new_parameters,
        )

    def __hash__(self) -> int:
        """
        Permite utilização em conjuntos e dicionários.

        Como dict não é hashable, os parâmetros são convertidos para
        uma tupla ordenada.
        """
        return hash(
            (
                self.action,
                self.priority,
                self.reason,
                tuple(sorted(self.parameters.items())),
            )
        )

    def __str__(self) -> str:
        if self.parameters:
            return (
                f"{self.action.value} "
                f"(priority={self.priority}, "
                f"parameters={self.parameters})"
            )

        return f"{self.action.value} (priority={self.priority})"

