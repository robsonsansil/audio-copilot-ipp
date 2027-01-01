"""
Audio Copilot

I-110.9 — Health

Representa o estado de saúde (Health) de um Plugin ou Driver do
Console Driver Framework.

Nesta etapa (I-110.9), Health é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar o estado de funcionamento de um componente.

Nenhum monitoramento em tempo real é realizado, nenhum heartbeat é
executado e nenhuma comunicação com equipamentos externos é
estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class Health:
    """
    Representa o estado de saúde de um componente.

    Cada instância identifica um estado conhecido pelo
    Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único do Health.

    status:
        Estado atual do componente.

    description:
        Descrição resumida do estado.
    """

    status: str
    description: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual do Health.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"status='{self.status}', "
            f"description='{self.description}')"
        )
