"""
Testes do
LibraryManager.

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

from knowledge_engine.library_manager import (
    LibraryManager,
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
            "dinâmico "
            "cardioide."
        ),
        "version": "1.0",
    }


def create_library(
    directory: Path,
) -> None:
    """
    Cria uma
    biblioteca de
    teste.
    """

    file = (
        directory
        / "microphones.json"
    )

    with file.open(
        "w",
        encoding="utf-8",
    ) as fp:

        json.dump(
            [
                create_item(),
            ],
            fp,
            ensure_ascii=False,
            indent=4,
        )


def test_load(
    tmp_path: Path,
) -> None:
    """
    Deve carregar
    a biblioteca.
    """

    create_library(
        tmp_path
    )

    manager = (
        LibraryManager()
    )

    manager.load(
        tmp_path
    )

    assert (
        manager.total_items
        == 1
    )


def test_reload(
    tmp_path: Path,
) -> None:
    """
    Deve recarregar
    a biblioteca.
    """

    create_library(
        tmp_path
    )

    manager = (
        LibraryManager()
    )

    manager.reload(
        tmp_path
    )

    assert (
        manager.total_items
        == 1
    )


def test_get() -> None:
    """
    Deve localizar
    um item pelo
    ID.
    """

    manager = (
        LibraryManager()
    )

    item = (
        KnowledgeItem
        .from_dict(
            create_item()
        )
    )

    manager.cache.add(
        item
    )

    assert (
        manager.get(
            "sm58"
        )
        is item
    )


def test_search() -> None:
    """
    Deve pesquisar
    um item.
    """

    manager = (
        LibraryManager()
    )

    item = (
        KnowledgeItem
        .from_dict(
            create_item()
        )
    )

    manager.cache.add(
        item
    )

    manager.index.build(
        manager.cache.all()
    )

    result = (
        manager.search(
            "cardioide"
        )
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        result[0]
        is item
    )


def test_all() -> None:
    """
    Deve retornar
    todos os
    itens.
    """

    manager = (
        LibraryManager()
    )

    item = (
        KnowledgeItem
        .from_dict(
            create_item()
        )
    )

    manager.cache.add(
        item
    )

    result = (
        manager.all()
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        result[0]
        is item
    )


def test_is_empty() -> None:
    """
    Deve indicar
    biblioteca
    vazia.
    """

    manager = (
        LibraryManager()
    )

    assert (
        manager.is_empty
    )


def test_total_items() -> None:
    """
    Deve retornar
    a quantidade
    de itens.
    """

    manager = (
        LibraryManager()
    )

    manager.cache.add(
        KnowledgeItem.from_dict(
            create_item()
        )
    )

    assert (
        manager.total_items
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar a
    biblioteca.
    """

    manager = (
        LibraryManager()
    )

    manager.cache.add(
        KnowledgeItem.from_dict(
            create_item()
        )
    )

    manager.index.build(
        manager.cache.all()
    )

    manager.clear()

    assert (
        manager.is_empty
    )

    assert (
        manager.total_items
        == 0
    )

    assert (
        manager.all()
        == []
    )


