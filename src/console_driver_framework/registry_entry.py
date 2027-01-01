"""
Audio Copilot

I-110.3 — RegistryEntry

Representa um registro de Plugin dentro do Plugin Registry do
Console Driver Framework.

Nesta etapa (I-110.3), RegistryEntry é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar um Plugin registrado.

Nenhuma validação, carregamento dinâmico, descoberta de consoles
ou comunicação com equipamentos externos é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class RegistryEntry:
    """
    Representa um registro de Plugin no Plugin Registry.

    Cada entrada identifica um Plugin conhecido pelo
    Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único do registro.

    plugin_name:
        Nome do Plugin.

    plugin_version:
        Versão do Plugin.
    """

    plugin_name: str
    plugin_version: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual do RegistryEntry.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"plugin_name='{self.plugin_name}', "
            f"plugin_version='{self.plugin_version}')"
        )

