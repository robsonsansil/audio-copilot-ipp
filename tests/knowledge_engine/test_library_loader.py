"""
Testes do
LibraryLoader.

I-102
"""

from __future__ import annotations

import json

from pathlib import (
    Path,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)

from knowledge_engine.library_loader import (
    LibraryLoader,
)


def create_item() -> dict:
    """
    Cria um item
    válido.
    """

    return {
        "id": "sm58",
        "name": "SM58",
        "category": "Microfone",
        "subcategory": (
            "Dinâmico"
        ),
        "manufacturer": (
            "Shure"
        ),
        "model": "SM58",
        "summary": (
            "Microfone "
            "dinâmico."
        ),
        "version": "1.0",
    }


def test_load_file(
    tmp_path: Path,
) -> None:
    """
    Deve carregar
    um arquivo.
    """

    file = (
        tmp_path
        / "items.json"
    )

    with file.open(
        "w",
        encoding="utf-8",
    ) as fp:

        json.dump(
            [
                create_item()
            ],
            fp,
        )

    loader = (
        LibraryLoader()
    )

    items = (
        loader.load_file(
            file
        )
    )

    assert (
        len(
            items
        )
        == 1
    )

    assert (
        isinstance(
            items[0],
            KnowledgeItem,
        )
    )


def test_load_directory(
    tmp_path: Path,
) -> None:
    """
    Deve carregar
    todos os
    arquivos.
    """

    for index in (
        range(2)
    ):

        file = (
            tmp_path
            / (
                f"file_{index}.json"
            )
        )

        with file.open(
            "w",
            encoding="utf-8",
        ) as fp:

            json.dump(
                [
                    create_item()
                ],
                fp,
            )

    loader = (
        LibraryLoader()
    )

    items = (
        loader.load_directory(
            tmp_path
        )
    )

    assert (
        len(
            items
        )
        == 2
    )


def test_load_missing_directory(
    tmp_path: Path,
) -> None:
    """
    Diretório
    inexistente deve
    retornar lista
    vazia.
    """

    loader = (
        LibraryLoader()
    )

    items = (
        loader.load_directory(
            tmp_path
            / "missing"
        )
    )

    assert (
        items
        == []
    )


def test_count_files(
    tmp_path: Path,
) -> None:
    """
    Deve contar os
    arquivos JSON.
    """

    for index in (
        range(3)
    ):

        file = (
            tmp_path
            / (
                f"file_{index}.json"
            )
        )

        file.write_text(
            "[]",
            encoding="utf-8",
        )

    loader = (
        LibraryLoader()
    )

    assert (
        loader.count_files(
            tmp_path
        )
        == 3
    )


def test_count_files_missing_directory(
    tmp_path: Path,
) -> None:
    """
    Diretório
    inexistente deve
    retornar zero.
    """

    loader = (
        LibraryLoader()
    )

    assert (
        loader.count_files(
            tmp_path
            / "missing"
        )
        == 0
    )


def test_is_valid_directory(
    tmp_path: Path,
) -> None:
    """
    Deve validar um
    diretório.
    """

    loader = (
        LibraryLoader()
    )

    assert (
        loader
        .is_valid_directory(
            tmp_path
        )
    )


def test_is_invalid_directory(
    tmp_path: Path,
) -> None:
    """
    Não deve validar
    diretório
    inexistente.
    """

    loader = (
        LibraryLoader()
    )

    assert (
        not loader
        .is_valid_directory(
            tmp_path
            / "missing"
        )
    )


