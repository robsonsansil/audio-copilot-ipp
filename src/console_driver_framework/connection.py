"""
Audio Copilot

I-110.5 — Connection

Representa uma conexão do Console Driver Framework.

Nesta etapa (I-110.5), Connection é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar uma conexão que poderá ser utilizada pelo Framework.

Nenhuma conexão real é estabelecida, nenhum protocolo é utilizado
e nenhuma comunicação com equipamentos externos é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class Connection:
    """
    Representa uma conexão do Console Driver Framework.

    Cada instância identifica uma conexão conhecida pelo
    Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único da conexão.

    host:
        Endereço da console digital.

    port:
        Porta utilizada para comunicação.
    """

    host: str
    port: int

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual da Connection.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"host='{self.host}', "
            f"port={self.port})"
        )

