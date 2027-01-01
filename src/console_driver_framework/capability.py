"""
Audio Copilot

I-110.8 — Capability

Representa uma capacidade (Capability) oferecida por um Plugin do
Console Driver Framework.

Nesta etapa (I-110.8), Capability é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar uma funcionalidade suportada por um Plugin.

Nenhuma operação é executada, nenhuma comunicação com equipamentos
externos é realizada e nenhuma regra de negócio é aplicada.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class Capability:
    """
    Representa uma capacidade suportada por um Plugin.

    Cada instância identifica uma funcionalidade conhecida pelo
    Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único da Capability.

    name:
        Nome da capacidade.

    description:
        Descrição resumida da capacidade.
    """

    name: str
    description: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual da Capability.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"name='{self.name}', "
            f"description='{self.description}')"
        )
