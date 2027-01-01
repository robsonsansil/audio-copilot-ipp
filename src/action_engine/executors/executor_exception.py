"""
Audio Copilot

M2.2 — Executor Exceptions

Define as exceções oficiais utilizadas pelo Action Engine.

Este módulo concentra todas as exceções relacionadas ao processo de
seleção e execução de Actions pelos Executors.

Autor: Audio Copilot
"""

from __future__ import annotations


class ExecutorError(Exception):
    """
    Exceção base do Action Engine.

    Todas as exceções específicas relacionadas aos Executors devem
    herdar desta classe.
    """


class ExecutorNotFoundError(ExecutorError):
    """
    Exceção lançada quando nenhum Executor suporta a Action recebida.
    """


class ExecutorExecutionError(ExecutorError):
    """
    Exceção lançada quando ocorre uma falha durante a execução de uma
    Action por um Executor.
    """

