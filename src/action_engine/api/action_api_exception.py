"""
Audio Copilot
M2.8 — Action API

Exceções oficiais da Action API.
"""

from __future__ import annotations


class ActionAPIError(Exception):
    """
    Exceção base da Action API.

    Toda falha relacionada à interface pública do Action Engine
    deverá utilizar esta exceção (ou subclasses dela).

    Nenhuma exceção interna da implementação deverá ser propagada
    diretamente aos consumidores da API.
    """

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.args!r})"

