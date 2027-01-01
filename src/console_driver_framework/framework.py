"""
Audio Copilot

I-110.1 — Framework Core

Representa o núcleo do Console Driver Framework.

Nesta etapa (I-110.1), o Framework Core fornece a estrutura central
que será utilizada pelos demais componentes do Console Driver
Framework.

O Framework não conhece fabricantes, modelos, protocolos ou consoles
digitais específicas. Sua responsabilidade é apenas representar a
camada central do Framework e disponibilizar uma API única para os
demais módulos da plataforma.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class Framework:
    """
    Representa o núcleo do Console Driver Framework.

    Cada instância identifica um Framework ativo dentro da plataforma.

    Attributes
    ----------
    id:
        Identificador único do Framework.

    name:
        Nome do Framework.

    version:
        Versão do Framework.
    """

    name: str
    version: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual do Framework.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"name='{self.name}', "
            f"version='{self.version}')"
        )

