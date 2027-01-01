"""
Audio Copilot

I-110.6 — Discovery

Representa uma descoberta de consoles digitais realizada pelo
Console Driver Framework.

Nesta etapa (I-110.6), Discovery é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar uma operação de descoberta.

Nenhuma varredura de rede é realizada, nenhum protocolo é utilizado
e nenhuma comunicação com equipamentos externos é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class Discovery:
    """
    Representa uma operação de descoberta de consoles digitais.

    Cada instância identifica uma operação de descoberta conhecida
    pelo Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único da operação.

    network:
        Rede onde a descoberta será realizada.

    protocol:
        Protocolo utilizado para a descoberta.
    """

    network: str
    protocol: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual da Discovery.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"network='{self.network}', "
            f"protocol='{self.protocol}')"
        )

