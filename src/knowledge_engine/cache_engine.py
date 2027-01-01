"""
Audio Copilot

M1.6 — Cache Engine

Responsável por manter toda a Biblioteca Oficial carregada em memória.

O Cache Engine é o proprietário das instâncias de IndexEntry.

Todos os índices armazenam apenas referências para esses objetos.
"""

from __future__ import annotations

from collections import OrderedDict

from .cache_entry import CacheEntry


class CacheEngine:
    """
    Mantém a biblioteca carregada em memória.
    """

    def __init__(self) -> None:
        self._entries: OrderedDict[str, CacheEntry] = OrderedDict()

    def load(self, entries: list[CacheEntry]) -> None:
        """
        Carrega completamente a biblioteca.

        Substitui todo o conteúdo anterior.
        """
        self.clear()

        for entry in entries:
            if entry.entry_id in self._entries:
                raise ValueError(
                    f"Duplicate entry_id: {entry.entry_id}"
                )

            self._entries[entry.entry_id] = entry

    def reload(self, entries: list[CacheEntry]) -> None:
        """
        Recarrega completamente o cache.
        """
        self.clear()
        self.load(entries)

    def clear(self) -> None:
        """
        Remove todo o conteúdo do cache.
        """
        self._entries.clear()

    def is_loaded(self) -> bool:
        """
        Indica se existe pelo menos uma entrada carregada.
        """
        return bool(self._entries)

    def size(self) -> int:
        """
        Quantidade de equipamentos armazenados.
        """
        return len(self._entries)

    def entries(self) -> list[CacheEntry]:
        """
        Retorna todas as entradas preservando
        a ordem original.
        """
        return list(self._entries.values())

    def get(self, entry_id: str) -> CacheEntry | None:
        """
        Obtém uma entrada pelo entry_id.
        """
        return self._entries.get(entry_id)

    def contains(self, entry_id: str) -> bool:
        """
        Verifica se o entry_id existe.
        """
        return entry_id in self._entries

