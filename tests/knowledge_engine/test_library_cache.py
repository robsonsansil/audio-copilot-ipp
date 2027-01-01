"""
Testes do
LibraryCache.

I-102
"""

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)

from knowledge_engine.library_cache import (
    LibraryCache,
)


def create_item() -> KnowledgeItem:
    """
    Cria um item
    de teste.
    """

    return KnowledgeItem(
        id="sm58",
        name="SM58",
        category="Microfone",
        manufacturer="Shure",
        model="SM58",
        version="1.0",
    )


def test_create_cache() -> None:
    """
    Deve criar um
    cache vazio.
    """

    cache = (
        LibraryCache()
    )

    assert (
        cache.is_empty
    )

    assert (
        cache.total_items
        == 0
    )


def test_add_item() -> None:
    """
    Deve adicionar
    um item.
    """

    cache = (
        LibraryCache()
    )

    item = (
        create_item()
    )

    cache.add(
        item
    )

    assert (
        cache.total_items
        == 1
    )

    assert (
        cache.exists(
            "sm58"
        )
    )


def test_get_item() -> None:
    """
    Deve localizar
    um item.
    """

    cache = (
        LibraryCache()
    )

    item = (
        create_item()
    )

    cache.add(
        item
    )

    result = (
        cache.get(
            "sm58"
        )
    )

    assert (
        result
        is item
    )


def test_get_unknown_item() -> None:
    """
    Não deve
    localizar item
    inexistente.
    """

    cache = (
        LibraryCache()
    )

    assert (
        cache.get(
            "xpto"
        )
        is None
    )


def test_remove_item() -> None:
    """
    Deve remover
    um item.
    """

    cache = (
        LibraryCache()
    )

    cache.add(
        create_item()
    )

    cache.remove(
        "sm58"
    )

    assert (
        cache.is_empty
    )


def test_exists() -> None:
    """
    Deve verificar
    existência.
    """

    cache = (
        LibraryCache()
    )

    cache.add(
        create_item()
    )

    assert (
        cache.exists(
            "sm58"
        )
    )

    assert (
        not cache.exists(
            "sm57"
        )
    )


def test_all() -> None:
    """
    Deve retornar
    todos os
    itens.
    """

    cache = (
        LibraryCache()
    )

    cache.add(
        create_item()
    )

    items = (
        cache.all()
    )

    assert (
        len(
            items
        )
        == 1
    )


def test_count() -> None:
    """
    Deve retornar
    a quantidade
    de itens.
    """

    cache = (
        LibraryCache()
    )

    cache.add(
        create_item()
    )

    assert (
        cache.count()
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar
    todo o cache.
    """

    cache = (
        LibraryCache()
    )

    cache.add(
        create_item()
    )

    cache.clear()

    assert (
        cache.is_empty
    )

    assert (
        cache.total_items
        == 0
    )


