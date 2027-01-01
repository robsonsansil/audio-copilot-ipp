"""
Testes do
LibraryValidator.

I-102
"""

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
)

from knowledge_engine.library_validator import (
    LibraryValidator,
)


def create_item() -> KnowledgeItem:
    """
    Cria um item
    válido.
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
            "dinâmico."
        ),
        version="1.0",
    )


def test_validate_valid_item() -> None:
    """
    Deve validar
    um item.
    """

    validator = (
        LibraryValidator()
    )

    assert (
        validator.validate(
            create_item()
        )
    )


def test_validate_invalid_item() -> None:
    """
    Não deve validar
    item inválido.
    """

    validator = (
        LibraryValidator()
    )

    item = (
        create_item()
    )

    item.id = ""

    assert (
        not validator.validate(
            item
        )
    )


def test_validate_all_valid() -> None:
    """
    Deve validar
    todos os
    itens.
    """

    validator = (
        LibraryValidator()
    )

    items = [
        create_item(),
        create_item(),
    ]

    assert (
        validator.validate_all(
            items
        )
    )


def test_validate_all_invalid() -> None:
    """
    Deve detectar
    item inválido.
    """

    validator = (
        LibraryValidator()
    )

    valid = (
        create_item()
    )

    invalid = (
        create_item()
    )

    invalid.id = ""

    assert (
        not validator.validate_all(
            [
                valid,
                invalid,
            ]
        )
    )


def test_invalid_items() -> None:
    """
    Deve retornar
    somente os
    itens inválidos.
    """

    validator = (
        LibraryValidator()
    )

    valid = (
        create_item()
    )

    invalid = (
        create_item()
    )

    invalid.id = ""

    result = (
        validator.invalid_items(
            [
                valid,
                invalid,
            ]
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
        == ""
    )


def test_valid_items() -> None:
    """
    Deve retornar
    somente os
    itens válidos.
    """

    validator = (
        LibraryValidator()
    )

    valid = (
        create_item()
    )

    invalid = (
        create_item()
    )

    invalid.id = ""

    result = (
        validator.valid_items(
            [
                valid,
                invalid,
            ]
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


def test_count_valid() -> None:
    """
    Deve contar
    os itens
    válidos.
    """

    validator = (
        LibraryValidator()
    )

    valid = (
        create_item()
    )

    invalid = (
        create_item()
    )

    invalid.id = ""

    assert (
        validator.count_valid(
            [
                valid,
                invalid,
            ]
        )
        == 1
    )


def test_count_invalid() -> None:
    """
    Deve contar
    os itens
    inválidos.
    """

    validator = (
        LibraryValidator()
    )

    valid = (
        create_item()
    )

    invalid = (
        create_item()
    )

    invalid.id = ""

    assert (
        validator.count_invalid(
            [
                valid,
                invalid,
            ]
        )
        == 1
    )


