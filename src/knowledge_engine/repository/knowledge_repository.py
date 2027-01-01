"""
Audio Copilot
Knowledge Engine

Knowledge Repository

Camada oficial de acesso à Biblioteca Oficial.

Esta classe conhece a estrutura da biblioteca e fornece métodos de
alto nível para carregamento dos equipamentos.

Nenhum outro módulo deverá acessar diretamente os arquivos JSON.

Responsabilidades
-----------------
- localizar arquivos da biblioteca
- carregar equipamentos
- salvar equipamentos
- atualizar equipamentos
- remover equipamentos
- listar categorias disponíveis

Não possui:

- validação
- cache
- indexação
- pesquisa
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from knowledge_engine.repository.base_repository import BaseRepository


class KnowledgeRepository(BaseRepository):
    """
    Repositório oficial da Biblioteca do Audio Copilot.
    """

    def __init__(self, library_path: Path | str) -> None:
        super().__init__(library_path)

    # ==========================================================
    # Equipamentos principais
    # ==========================================================

    def load_microphones(self) -> list[dict[str, Any]]:
        return self.load("microphones.json")

    def load_speakers(self) -> list[dict[str, Any]]:
        return self.load("speakers.json")

    def load_consoles(self) -> list[dict[str, Any]]:
        return self.load("consoles.json")

    def load_amplifiers(self) -> list[dict[str, Any]]:
        return self.load("amplifiers.json")

    # ==========================================================
    # Instrumentos
    # ==========================================================

    def load_acoustic_guitars(self) -> list[dict[str, Any]]:
        return self.load("instruments/guitars/acoustic_guitars.json")

    def load_electric_guitars(self) -> list[dict[str, Any]]:
        return self.load("instruments/guitars/electric_guitars.json")

    def load_keyboards(self) -> list[dict[str, Any]]:
        return self.load("instruments/guitars/keyboards.json")

    def load_basses(self) -> list[dict[str, Any]]:
        return self.load("instruments/strings/basses.json")

    def load_cajons(self) -> list[dict[str, Any]]:
        return self.load("instruments/percussion/cajons.json")

    def load_electronic_drums(self) -> list[dict[str, Any]]:
        return self.load("instruments/percussion/electronic_drums.json")

    # ==========================================================
    # Métodos genéricos
    # ==========================================================

    def load_category(self, relative_path: str) -> list[dict[str, Any]]:
        """
        Carrega qualquer categoria da biblioteca.
        """
        return self.load(relative_path)

    def save_category(
        self,
        relative_path: str,
        data: list[dict[str, Any]]
    ) -> None:
        """
        Salva uma categoria da biblioteca.
        """
        self.save(relative_path, data)

    def update_category(
        self,
        relative_path: str,
        data: list[dict[str, Any]]
    ) -> None:
        """
        Atualiza uma categoria da biblioteca.
        """
        self.update(relative_path, data)

    def delete_category(self, relative_path: str) -> None:
        """
        Remove uma categoria da biblioteca.
        """
        self.delete(relative_path)

    def list_categories(self) -> list[Path]:
        """
        Lista todos os arquivos JSON existentes na biblioteca.
        """
        return self.list_files()

