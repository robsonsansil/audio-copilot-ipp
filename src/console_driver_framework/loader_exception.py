"""
Audio Copilot

I-110.4 — Loader Exceptions

Define as exceções oficiais utilizadas pelo Plugin Loader do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao carregamento
de Plugins dentro do Framework.

Nesta etapa (I-110.4), as exceções abrangem apenas a validação da
estrutura básica do Loader e de suas operações.

Autor: Audio Copilot
"""

from __future__ import annotations


class LoaderError(Exception):
    """
    Exceção base do Plugin Loader.

    Todas as exceções específicas relacionadas ao Loader deverão
    herdar desta classe.
    """


class InvalidLoaderError(LoaderError):
    """
    Exceção lançada quando uma instância de Loader é inválida
    ou inexistente.
    """


class LoaderInitializationError(LoaderError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização do Plugin Loader.
    """

