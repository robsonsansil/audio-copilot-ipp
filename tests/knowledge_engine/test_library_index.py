"""
Testes do
LibraryIndex.

I-102
"""

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)

from knowledge_engine.library_index import (
    LibraryIndex,
)


def create_item(
    item_id: str = "sm58",
    name: str = "SM58",
    category: str = "Microfone",
    manufacturer: str = "Shure",
) -> KnowledgeItem:
    """
    Cria um item
    de teste.
    """

    return KnowledgeItem(
        id=item_id,
        name=name,
        category=category,
        manufacturer=manufacturer,
        model=name,
        summary=(
            "Microfone "
            "dinâmico "
            "cardioide."
        ),
        tags=[
            "voz",
        ],
        keywords=[
            "microfone",
        ],
        aliases=[
            "Shure SM58",
        ],
        metadata={
            "polar_pattern": (
                "Cardioid"
            ),
        },
        version="1.0",
    )


def test_create_index() -> None:
    """
    Deve criar um
    índice vazio.
    """

    index = (
        LibraryIndex()
    )

    assert (
        index.total_items
        == 0
    )


def test_build() -> None:
    """
    Deve construir
    o índice.
    """

    index = (
        LibraryIndex()
    )

    index.build(
        [
            create_item(),
        ]
    )

    assert (
        index.total_items
        == 1
    )


def test_find_by_id() -> None:
    """
    Deve localizar
    pelo ID.
    """

    item = (
        create_item()
    )

    index = (
        LibraryIndex()
    )

    index.build(
        [
            item,
        ]
    )

    result = (
        index.find_by_id(
            "sm58"
        )
    )

    assert (
        result
        is item
    )


def test_find_by_id_unknown() -> None:
    """
    Não deve
    localizar ID
    inexistente.
    """

    index = (
        LibraryIndex()
    )

    index.build(
        [
            create_item(),
        ]
    )

    assert (
        index.find_by_id(
            "xpto"
        )
        is None
    )


def test_find_by_name() -> None:
    """
    Deve localizar
    pelo nome.
    """

    item = (
        create_item()
    )

    index = (
        LibraryIndex()
    )

    index.build(
        [
            item,
        ]
    )

    result = (
        index.find_by_name(
            "SM58"
        )
    )

    assert (
        result
        is item
    )


def test_find_by_name_unknown() -> None:
    """
    Não deve
    localizar nome
    inexistente.
    """

    index = (
        LibraryIndex()
    )

    index.build(
        [
            create_item(),
        ]
    )

    assert (
        index.find_by_name(
            "Beta58"
        )
        is None
    )


def test_find_by_category() -> None:
    """
    Deve localizar
    pela categoria.
    """

    index = (
        LibraryIndex()
    )

    index.build(
        [
            create_item(),
            create_item(
                item_id="x32",
                name="X32",
                category="Console",
                manufacturer="Behringer",
            ),
        ]
    )

    result = (
        index.find_by_category(
            "Microfone"
        )
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        result[0].id
        == "sm58"
    )


def test_find_by_manufacturer() -> None:
    """
    Deve localizar
    pelo fabricante.
    """

    index = (
        LibraryIndex()
    )

    index.build(
        [
            create_item(),
            create_item(
                item_id="sm57",
                name="SM57",
            ),
            create_item(
                item_id="x32",
                name="X32",
                category="Console",
                manufacturer="Behringer",
            ),
        ]
    )

    result = (
        index.find_by_manufacturer(
            "Shure"
        )
    )

    assert (
        len(
            result
        )
        == 2
    )


def test_search() -> None:
    """
    Deve realizar
    pesquisa
    textual.
    """

    index = (
        LibraryIndex()
    )

    index.build(
        [
            create_item(),
        ]
    )

    result = (
        index.search(
            "cardioide"
        )
    )

    assert (
        len(
            result
        )
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar
    o índice.
    """

    index = (
        LibraryIndex()
    )

    index.build(
        [
            create_item(),
        ]
    )

    index.clear()

    assert (
        index.total_items
        == 0
    )


