"""
Audio Copilot

I-110.1 — Framework Exceptions

Define as exceções oficiais utilizadas pelo Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao núcleo do
Framework.

Nesta etapa (I-110.1), as exceções abrangem apenas a validação da
estrutura básica do Framework e a inicialização de seus componentes.

Autor: Audio Copilot
"""

from __future__ import annotations


class FrameworkError(Exception):
    """
    Exceção base do Console Driver Framework.

    Todas as exceções específicas relacionadas ao Framework deverão
    herdar desta classe.
    """


class InvalidFrameworkError(FrameworkError):
    """
    Exceção lançada quando uma instância de Framework é inválida
    ou inexistente.
    """


class FrameworkInitializationError(FrameworkError):
    """
    Exceção lançada quando ocorre uma falha durante a inicialização
    do Console Driver Framework.
    """

