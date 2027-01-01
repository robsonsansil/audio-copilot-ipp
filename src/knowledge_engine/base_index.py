"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    base_index.py

Descrição:
    Classe base para todos os índices.

Responsabilidades:
    - Armazenar entradas indexadas.
    - Normalizar chaves.
    - Evitar duplicação.
    - Preservar ordem de inserção.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .index_entry import IndexEntry


class BaseIndex(ABC):
    """
    Classe base para todos os índices.
    """

    def __init__(self) -> None:
        self._index: dict[str, list[IndexEntry]] = {}

    @abstractmethod
    def extract_keys(self, entry: IndexEntry) -> list[str]:
        """
        Retorna as chaves utilizadas para indexar uma entrada.
        """
        raise NotImplementedError

    def add_entry(self, entry: IndexEntry) -> None:
        """
        Adiciona uma entrada ao índice.
        """
        for key in self.extract_keys(entry):
            normalized = self._normalize(key)

            if normalized not in self._index:
                self._index[normalized] = []

            if entry not in self._index[normalized]:
                self._index[normalized].append(entry)

    def remove_entry(self, entry: IndexEntry) -> bool:
        """
        Remove uma entrada do índice.
        """
        removed = False

        for key in self.extract_keys(entry):
            normalized = self._normalize(key)

            if normalized not in self._index:
                continue

            entries = self._index[normalized]

            if entry in entries:
                entries.remove(entry)
                removed = True

                if not entries:
                    del self._index[normalized]

        return removed

    def find(self, key: str) -> list[IndexEntry]:
        """
        Procura uma chave.
        """
        return list(self._index.get(self._normalize(key), []))

    def keys(self) -> list[str]:
        """
        Retorna todas as chaves ordenadas alfabeticamente.
        """
        return sorted(self._index.keys())

    def count_keys(self) -> int:
        """
        Quantidade de chaves distintas.
        """
        return len(self._index)

    def count_entries(self) -> int:
        """
        Quantidade total de referências armazenadas.
        """
        return sum(len(entries) for entries in self._index.values())

    def clear(self) -> None:
        """
        Remove todo o conteúdo do índice.
        """
        self._index.clear()

    @staticmethod
    def _normalize(value: str) -> str:
        """
        Normaliza uma chave.
        """
        return value.strip().lower()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(keys={self.count_keys()}, "
            f"entries={self.count_entries()})"
        )

