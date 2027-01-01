"""
Audio Copilot

I-110.4 — Loader

Representa um carregador de Plugins do Console Driver Framework.

Nesta etapa (I-110.4), Loader é apenas um objeto de dados
responsável por armazenar as informações básicas necessárias para
identificar um Plugin que deverá ser carregado pelo Framework.

Nenhum carregamento dinâmico, descoberta de consoles,
abertura de conexões ou comunicação com equipamentos externos é
realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class Loader:
    """
    Representa um carregador de Plugin.

    Cada instância identifica uma operação de carregamento de um
    Plugin conhecida pelo Console Driver Framework.

    Attributes
    ----------
    id:
        Identificador único do Loader.

    plugin_name:
        Nome do Plugin que será carregado.

    plugin_version:
        Versão do Plugin que será carregada.
    """

    plugin_name: str
    plugin_version: str

    id: str = field(default_factory=lambda: str(uuid4()))

    def __repr__(self) -> str:
        """
        Representação textual do Loader.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', "
            f"plugin_name='{self.plugin_name}', "
            f"plugin_version='{self.plugin_version}')"
        )

