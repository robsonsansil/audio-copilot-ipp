"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Representa o plano de
decisão produzido pelo
Decision Engine.

O plano contém todas as
ações sugeridas para que
outras camadas possam
executá-las posteriormente.

O Decision Engine nunca
executa ações.

Sua responsabilidade é
apenas planejar.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)


@dataclass(
    slots=True,
)
class DecisionPlan:
    """
    Plano de decisão
    produzido pelo
    Decision Engine.

    Contém uma sequência
    estruturada de ações
    sugeridas.
    """

    name: str = ""

    description: str = ""

    actions: list[
        str
    ] = field(
        default_factory=list,
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    def add_action(
        self,
        action: str,
    ) -> None:
        """
        Adiciona uma
        ação ao plano.
        """

        self.actions.append(
            action
        )

    def add_metadata(
        self,
        key: str,
        value: object,
    ) -> None:
        """
        Adiciona um
        metadado ao
        plano.
        """

        self.metadata[
            key
        ] = value

    def get_metadata(
        self,
        key: str,
        default: object | None = (
            None
        ),
    ) -> object | None:
        """
        Obtém um
        metadado do
        plano.
        """

        return (
            self.metadata.get(
                key,
                default,
            )
        )

    @property
    def has_actions(
        self,
    ) -> bool:
        """
        Indica se o
        plano possui
        ações.
        """

        return (
            len(
                self.actions
            )
            > 0
        )

    @property
    def has_metadata(
        self,
    ) -> bool:
        """
        Indica se o
        plano possui
        metadados.
        """

        return (
            len(
                self.metadata
            )
            > 0
        )

    @property
    def total_actions(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        ações.
        """

        return len(
            self.actions
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se o
        plano está
        vazio.
        """

        return (
            self.total_actions
            == 0
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa todo o
        plano.
        """

        self.actions.clear()

        self.metadata.clear()

        self.name = ""

        self.description = ""

    def to_dict(
        self,
    ) -> dict[
        str,
        object,
    ]:
        """
        Converte o
        plano para
        dicionário.
        """

        return {
            "name": (
                self.name
            ),
            "description": (
                self.description
            ),
            "actions": (
                self.actions.copy()
            ),
            "metadata": (
                self.metadata.copy()
            ),
        }