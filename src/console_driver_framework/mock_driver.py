"""
Audio Copilot

I-110.10 — MockDriver

Representa um Driver de Referência (Mock) do Console Driver
Framework.

Nesta etapa (I-110.10), MockDriver é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar um Driver simulado que poderá ser utilizado para testes
e validações da arquitetura do Framework.

Nenhuma comunicação com consoles digitais é realizada, nenhum
protocolo é implementado e nenhuma operação real é executada.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class MockDriver:
    """
    Representa um Driver de Referência (Mock).

    Cada instância identifica um Driver conhecido pelo
    Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único do Driver.

    name:
        Nome do Driver.

    version:
        Versão do Driver.
    """

    name: str
    version: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual do MockDriver.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"name='{self.name}', "
            f"version='{self.version}')"
        )
