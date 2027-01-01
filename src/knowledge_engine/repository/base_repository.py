"""
Audio Copilot
Knowledge Engine

Base Repository

Classe base responsável pelas operações genéricas de acesso aos
arquivos da Biblioteca Oficial.

Todos os repositórios especializados devem herdar desta classe.

Responsabilidades
-----------------
- localizar arquivos
- carregar JSON
- salvar JSON
- atualizar conteúdo
- remover arquivos
- verificar existência
- recarregar dados

Esta classe NÃO possui nenhuma regra de negócio.
Toda validação será realizada pelos Validators.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class BaseRepository:
    """
    Classe base para acesso aos arquivos da Biblioteca Oficial.
    """

    def __init__(self, library_path: Path | str) -> None:
        """
        Inicializa o repositório.

        Parameters
        ----------
        library_path
            Caminho da Biblioteca Oficial.
        """
        self._library_path = Path(library_path)

    @property
    def library_path(self) -> Path:
        """
        Retorna o caminho da biblioteca.
        """
        return self._library_path

    def exists(self, relative_path: str | Path) -> bool:
        """
        Verifica se um arquivo existe.

        Parameters
        ----------
        relative_path
            Caminho relativo dentro da biblioteca.
        """
        return self._resolve(relative_path).exists()

    def load(self, relative_path: str | Path) -> Any:
        """
        Carrega um arquivo JSON.

        Parameters
        ----------
        relative_path
            Caminho relativo do arquivo.

        Returns
        -------
        Any
            Conteúdo carregado do JSON.
        """
        file_path = self._resolve(relative_path)

        with file_path.open(
            "r",
            encoding="utf-8"
        ) as file:
            return json.load(file)

    def save(
        self,
        relative_path: str | Path,
        data: Any,
        *,
        indent: int = 4
    ) -> None:
        """
        Salva um arquivo JSON.

        Parameters
        ----------
        relative_path
            Caminho relativo.

        data
            Dados a serem gravados.
        """
        file_path = self._resolve(relative_path)

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with file_path.open(
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                data,
                file,
                indent=indent,
                ensure_ascii=False
            )

    def update(
        self,
        relative_path: str | Path,
        data: Any
    ) -> None:
        """
        Atualiza completamente um arquivo JSON.

        Nesta implementação, update é equivalente a save().
        """
        self.save(relative_path, data)

    def delete(
        self,
        relative_path: str | Path
    ) -> None:
        """
        Remove um arquivo da biblioteca.
        """
        file_path = self._resolve(relative_path)

        if file_path.exists():
            file_path.unlink()

    def reload(
        self,
        relative_path: str | Path
    ) -> Any:
        """
        Recarrega um arquivo da biblioteca.

        Atualmente é equivalente a load().
        Futuramente poderá invalidar cache automaticamente.
        """
        return self.load(relative_path)

    def list_files(
        self,
        pattern: str = "*.json"
    ) -> list[Path]:
        """
        Lista todos os arquivos da biblioteca.

        Parameters
        ----------
        pattern
            Padrão de busca.

        Returns
        -------
        list[Path]
        """
        return sorted(
            self.library_path.rglob(pattern)
        )

    def _resolve(
        self,
        relative_path: str | Path
    ) -> Path:
        """
        Resolve um caminho relativo para absoluto.
        """
        return self.library_path / relative_path

