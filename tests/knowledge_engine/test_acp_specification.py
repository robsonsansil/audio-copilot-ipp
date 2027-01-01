"""
Testes da
ACPSpecification.

I-102
"""

from knowledge_engine.acp_specification import (
    ACPSpecification,
)

from knowledge_engine.knowledge_item import (
    KnowledgeItem,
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


def test_create_specification() -> None:
    """
    Deve criar a
    especificação.
    """

    specification = (
        ACPSpecification()
    )

    assert (
        specification.version
        == "1.0"
    )

    assert (
        "id"
        in specification.required_fields
    )


def test_validate_valid_item() -> None:
    """
    Deve validar um
    item válido.
    """

    specification = (
        ACPSpecification()
    )

    assert (
        specification.validate(
            create_item()
        )
    )


def test_validate_invalid_id() -> None:
    """
    Não deve validar
    item sem id.
    """

    specification = (
        ACPSpecification()
    )

    item = (
        create_item()
    )

    item.id = ""

    assert (
        not specification.validate(
            item
        )
    )


def test_validate_invalid_name() -> None:
    """
    Não deve validar
    item sem nome.
    """

    specification = (
        ACPSpecification()
    )

    item = (
        create_item()
    )

    item.name = ""

    assert (
        not specification.validate(
            item
        )
    )


def test_validate_invalid_category() -> None:
    """
    Não deve validar
    item sem
    categoria.
    """

    specification = (
        ACPSpecification()
    )

    item = (
        create_item()
    )

    item.category = ""

    assert (
        not specification.validate(
            item
        )
    )


def test_validate_invalid_version() -> None:
    """
    Não deve validar
    versão diferente.
    """

    specification = (
        ACPSpecification()
    )

    item = (
        create_item()
    )

    item.version = (
        "2.0"
    )

    assert (
        not specification.validate(
            item
        )
    )


def test_is_compatible() -> None:
    """
    Deve verificar
    compatibilidade.
    """

    specification = (
        ACPSpecification()
    )

    assert (
        specification.is_compatible(
            "1.0"
        )
    )

    assert (
        not specification.is_compatible(
            "2.0"
        )
    )


def test_schema() -> None:
    """
    Deve retornar o
    schema oficial.
    """

    specification = (
        ACPSpecification()
    )

    schema = (
        specification.schema()
    )

    assert (
        schema["version"]
        == "1.0"
    )

    assert (
        "required_fields"
        in schema
    )

    assert (
        "id"
        in schema[
            "required_fields"
        ]
    )


