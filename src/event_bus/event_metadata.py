"""
Metadados dos
eventos do
Event Bus.

I-100.8
"""

from dataclasses import (
    dataclass,
    field,
)
from typing import (
    Any,
)


@dataclass(slots=True)
class EventMetadata:
    """
    Armazena
    metadados
    adicionais de
    um evento.
    """

    values: dict[
        str,
        Any,
    ] = field(
        default_factory=dict,
    )

    @property
    def total(
        self,
    ) -> int:
        """
        Quantidade de
        metadados.
        """

        return len(
            self.values
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se está
        vazio.
        """

        return (
            self.total
            == 0
        )

    def add(
        self,
        key: str,
        value: Any,
    ) -> None:
        """
        Adiciona um
        metadado.
        """

        self.values[
            key
        ] = value

    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        """
        Obtém um
        metadado.
        """

        return self.values.get(
            key,
            default,
        )

    def remove(
        self,
        key: str,
    ) -> None:
        """
        Remove um
        metadado.
        """

        self.values.pop(
            key,
            None,
        )

    def contains(
        self,
        key: str,
    ) -> bool:
        """
        Verifica se a
        chave existe.
        """

        return (
            key
            in self.values
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        metadados.
        """

        self.values.clear()

    def update(
        self,
        values: dict[
            str,
            Any,
        ],
    ) -> None:
        """
        Atualiza os
        metadados.
        """

        self.values.update(
            values,
        )

    def copy(
        self,
    ) -> "EventMetadata":
        """
        Retorna uma
        cópia.
        """

        return EventMetadata(
            values=dict(
                self.values,
            ),
        )

