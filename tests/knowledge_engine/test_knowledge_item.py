"""
Testes do
KnowledgeItem.

I-102
"""

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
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
        subcategory="Dinâmico",
        manufacturer="Shure",
        model="SM58",
        summary=(
            "Microfone "
            "dinâmico "
            "cardioide."
        ),
        tags=[
            "voz",
            "palco",
        ],
        keywords=[
            "microfone",
            "sm58",
        ],
        aliases=[
            "Shure SM58",
        ],
        related=[
            "sm57",
        ],
        references=[
            "manual",
        ],
        metadata={
            "polar_pattern": (
                "Cardioid"
            ),
            "phantom_power": (
                False
            ),
        },
        version="1.0",
        priority=10,
    )


def test_create_item() -> None:
    """
    Deve criar
    um item.
    """

    item = (
        create_item()
    )

    assert (
        item.id
        == "sm58"
    )

    assert (
        item.name
        == "SM58"
    )

    assert (
        item.category
        == "Microfone"
    )


def test_matches_name() -> None:
    """
    Deve localizar
    pelo nome.
    """

    item = (
        create_item()
    )

    assert (
        item.matches(
            "SM58"
        )
    )


def test_matches_alias() -> None:
    """
    Deve localizar
    pelo alias.
    """

    item = (
        create_item()
    )

    assert (
        item.matches(
            "Shure SM58"
        )
    )


def test_matches_keyword() -> None:
    """
    Deve localizar
    pela keyword.
    """

    item = (
        create_item()
    )

    assert (
        item.matches(
            "microfone"
        )
    )


def test_matches_invalid() -> None:
    """
    Não deve
    localizar.
    """

    item = (
        create_item()
    )

    assert (
        not item.matches(
            "Console"
        )
    )


def test_contains() -> None:
    """
    Deve localizar
    texto parcial.
    """

    item = (
        create_item()
    )

    assert (
        item.contains(
            "cardioide"
        )
    )

    assert (
        item.contains(
            "shure"
        )
    )


def test_search_text() -> None:
    """
    Deve gerar o
    texto de busca.
    """

    item = (
        create_item()
    )

    text = (
        item.search_text
    )

    assert (
        "sm58"
        in text
    )

    assert (
        "microfone"
        in text
    )

    assert (
        "cardioid"
        in text
    )


def test_to_dict() -> None:
    """
    Deve exportar
    o item.
    """

    item = (
        create_item()
    )

    data = (
        item.to_dict()
    )

    assert (
        data["id"]
        == "sm58"
    )

    assert (
        data["name"]
        == "SM58"
    )

    assert (
        data["manufacturer"]
        == "Shure"
    )


def test_from_dict() -> None:
    """
    Deve importar
    o item.
    """

    original = (
        create_item()
    )

    restored = (
        KnowledgeItem
        .from_dict(
            original
            .to_dict()
        )
    )

    assert (
        restored.id
        == original.id
    )

    assert (
        restored.name
        == original.name
    )

    assert (
        restored.metadata
        == original.metadata
    )

    assert (
        restored.tags
        == original.tags
    )


