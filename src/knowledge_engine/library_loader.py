"""
Audio Copilot
-----------------
I-102 - Knowledge Engine

Responsável pelo
carregamento da
biblioteca oficial
de conhecimento.
"""

from __future__ import annotations

import json

from dataclasses import (
    dataclass,
)

from pathlib import (
    Path,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)


@dataclass(
    slots=True,
)
class LibraryLoader:
    """
    Carrega os
    arquivos da
    biblioteca.
    """

    def load_file(
        self,
        file: Path,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Carrega um
        único arquivo.
        """

        with file.open(
            mode="r",
            encoding="utf-8",
        ) as fp:

            data = json.load(
                fp
            )

        return [
            KnowledgeItem.from_dict(
                item
            )
            for item
            in data
        ]

    def load_directory(
        self,
        directory: Path,
    ) -> list[
        KnowledgeItem
    ]:
        """
        Carrega todos
        os arquivos de
        um diretório.
        """

        items: list[
            KnowledgeItem
        ] = []

        if (
            not directory.exists()
        ):
            return items

        for file in sorted(
            directory.glob(
                "*.json"
            )
        ):

            items.extend(
                self.load_file(
                    file
                )
            )

        return items

    def count_files(
        self,
        directory: Path,
    ) -> int:
        """
        Conta os
        arquivos JSON.
        """

        if (
            not directory.exists()
        ):
            return 0

        return len(
            list(
                directory.glob(
                    "*.json"
                )
            )
        )

    def is_valid_directory(
        self,
        directory: Path,
    ) -> bool:
        """
        Verifica se o
        diretório
        existe.
        """

        return (
            directory.exists()
            and
            directory.is_dir()
        )

