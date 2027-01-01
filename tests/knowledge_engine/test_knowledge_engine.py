"""
Testes do
KnowledgeEngine.

I-102
"""

from __future__ import annotations

import json

from pathlib import (
    Path,
)

from knowledge_engine.knowledge_engine import (
    KnowledgeEngine,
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

    engine = (
        KnowledgeEngine()
    )

    engine.load(
        tmp_path
    )

    assert (
        engine.total_items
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

    engine = (
        KnowledgeEngine()
    )

    engine.reload(
        tmp_path
    )

    assert (
        engine.total_items
        == 1
    )


def test_get(
    tmp_path: Path,
) -> None:
    """
    Deve localizar
    um item pelo
    ID.
    """

    create_library(
        tmp_path
    )

    engine = (
        KnowledgeEngine()
    )

    engine.load(
        tmp_path
    )

    item = (
        engine.get(
            "sm58"
        )
    )

    assert (
        item
        is not None
    )

    assert (
        item.id
        == "sm58"
    )


def test_search(
    tmp_path: Path,
) -> None:
    """
    Deve pesquisar
    um item.
    """

    create_library(
        tmp_path
    )

    engine = (
        KnowledgeEngine()
    )

    engine.load(
        tmp_path
    )

    result = (
        engine.search(
            "cardioide"
        )
    )

    assert (
        len(
            result
        )
        == 1
    )


def test_all(
    tmp_path: Path,
) -> None:
    """
    Deve retornar
    todos os
    itens.
    """

    create_library(
        tmp_path
    )

    engine = (
        KnowledgeEngine()
    )

    engine.load(
        tmp_path
    )

    items = (
        engine.all()
    )

    assert (
        len(
            items
        )
        == 1
    )


def test_is_empty() -> None:
    """
    Deve indicar
    biblioteca
    vazia.
    """

    engine = (
        KnowledgeEngine()
    )

    assert (
        engine.is_empty
    )


def test_total_items(
    tmp_path: Path,
) -> None:
    """
    Deve retornar
    a quantidade
    de itens.
    """

    create_library(
        tmp_path
    )

    engine = (
        KnowledgeEngine()
    )

    engine.load(
        tmp_path
    )

    assert (
        engine.total_items
        == 1
    )


def test_clear(
    tmp_path: Path,
) -> None:
    """
    Deve limpar a
    biblioteca.
    """

    create_library(
        tmp_path
    )

    engine = (
        KnowledgeEngine()
    )

    engine.load(
        tmp_path
    )

    engine.clear()

    assert (
        engine.is_empty
    )

    assert (
        engine.total_items
        == 0
    )

    assert (
        engine.all()
        == []
    )


