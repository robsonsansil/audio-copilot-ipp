"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Responsável por validar
um Decision Plan antes
de sua utilização.

O Validator não altera
o plano.

Sua responsabilidade é
verificar se o plano é
válido.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from decision_engine.models.decision_plan import (
    DecisionPlan,
)


@dataclass(
    slots=True,
)
class DecisionValidator:
    """
    Valida um
    Decision Plan.
    """

    warnings: list[
        str
    ] = field(
        default_factory=list,
    )

    errors: list[
        str
    ] = field(
        default_factory=list,
    )

    def validate(
        self,
        plan: DecisionPlan,
    ) -> bool:
        """
        Executa todas as
        validações.

        Retorna True
        quando o plano é
        considerado
        válido.
        """

        self.clear()

        if (
            plan.is_empty
        ):
            self.errors.append(
                (
                    "Plano de decisão "
                    "vazio."
                )
            )

        if (
            not plan.name.strip()
        ):
            self.warnings.append(
                (
                    "Plano sem nome."
                )
            )

        if (
            not plan.description.strip()
        ):
            self.warnings.append(
                (
                    "Plano sem "
                    "descrição."
                )
            )

        return (
            not self.has_errors
        )

    @property
    def has_warnings(
        self,
    ) -> bool:
        """
        Indica se existem
        avisos.
        """

        return (
            len(
                self.warnings
            )
            > 0
        )

    @property
    def has_errors(
        self,
    ) -> bool:
        """
        Indica se existem
        erros.
        """

        return (
            len(
                self.errors
            )
            > 0
        )

    @property
    def is_valid(
        self,
    ) -> bool:
        """
        Indica se a
        última validação
        foi bem-sucedida.
        """

        return (
            not self.has_errors
        )

    def report(
        self,
    ) -> dict[
        str,
        object,
    ]:
        """
        Retorna um
        relatório da
        validação.
        """

        return {
            "valid": (
                self.is_valid
            ),
            "warnings": (
                self.warnings.copy()
            ),
            "errors": (
                self.errors.copy()
            ),
        }

    def clear(
        self,
    ) -> None:
        """
        Limpa os
        resultados da
        validação.
        """

        self.warnings.clear()

        self.errors.clear()