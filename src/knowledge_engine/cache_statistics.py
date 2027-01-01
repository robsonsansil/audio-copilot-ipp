"""
Audio Copilot

M1.6 — Cache Engine

Responsável por representar as estatísticas do cache.

Esta classe não modifica o cache.

Ela apenas encapsula as informações estatísticas
fornecidas pelo CacheEngine.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CacheStatistics:
    """
    Estatísticas do Cache Engine.
    """

    entry_count: int
    loaded: bool

