"""
Audio Copilot
M1.5 - Index Engine

Arquivo:
    index_entry.py

Descrição:
    Representa um equipamento preparado para indexação.

Regras:
    - Imutável.
    - Sem regras de negócio.
    - Apenas armazenamento de dados.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class IndexEntry:
    """
    Representa uma entrada da biblioteca utilizada pelo Index Engine.
    """

    entry_id: str
    brand: str
    model: str
    category: str
    application: str
    tags: list[str]
    attributes: dict[str, Any]

