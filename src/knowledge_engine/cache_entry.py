"""
Audio Copilot

M1.6 — Cache Engine

CacheEntry é apenas um alias para IndexEntry.

O Cache Engine é o proprietário das instâncias de IndexEntry
armazenadas em memória.

Não existe uma cópia dos objetos da biblioteca.
Todo o sistema trabalha sobre a mesma instância.
"""

from .index_entry import IndexEntry

CacheEntry = IndexEntry

__all__ = ["CacheEntry"]

