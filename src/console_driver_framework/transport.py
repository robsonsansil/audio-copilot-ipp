"""
Audio Copilot

I-110.7 — Transport

Representa um transporte de comunicação do Console Driver Framework.

Nesta etapa (I-110.7), Transport é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar um transporte que poderá ser utilizado pelo Framework.

Nenhum protocolo de comunicação é implementado, nenhuma conexão é
estabelecida e nenhuma comunicação com equipamentos externos é
realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class Transport:
    """
    Representa um transporte de comunicação.

    Cada instância identifica um transporte conhecido pelo
    Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único do transporte.

    protocol:
        Nome do protocolo de transporte.

    description:
        Descrição resumida do transporte.
    """

    protocol: str
    description: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual do Transport.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"protocol='{self.protocol}', "
            f"description='{self.description}')"
        )
