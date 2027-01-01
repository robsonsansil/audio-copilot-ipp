"""
Testes da classe AliasValidator.
"""

from __future__ import annotations

import pytest

from knowledge_engine.validators.alias_validator import AliasValidator


def _validator() -> AliasValidator:
    """
    Cria um AliasValidator padrão.
    """
    return AliasValidator()


def test_constructor_default_field() -> None:
    """
    Deve utilizar o campo 'aliases' por padrão.
    """
    validator = _validator()

    assert validator.alias_field == "aliases"


def test_constructor_custom_field() -> None:
    """
    Deve aceitar um nome de campo personalizado.
    """
    validator = AliasValidator("synonyms")

    assert validator.alias_field == "synonyms"


def test_validate_document_without_aliases() -> None:
    """
    Documento sem aliases deve ser considerado válido.
    """
    validator = _validator()

    result = validator.validate(
        {
            "brand": "Shure",
            "model": "SM58",
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_valid_aliases() -> None:
    """
    Deve validar corretamente uma lista de aliases válida.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "SM58",
                "Shure SM58",
                "Vocal Mic",
            ]
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_aliases_must_be_list() -> None:
    """
    O campo aliases deve ser uma lista.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": "SM58",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "aliases"
    assert error.message == "Aliases deve ser uma lista."


def test_validate_alias_item_must_be_string() -> None:
    """
    Todos os aliases devem ser strings.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "SM58",
                123,
            ]
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "aliases[1]"
    assert error.message == "Alias deve ser uma string."


def test_validate_empty_alias() -> None:
    """
    Não deve aceitar alias vazio.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "SM58",
                "",
            ]
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    assert result.errors[0].message == "Alias não pode ser vazio."


def test_validate_blank_alias() -> None:
    """
    Não deve aceitar alias contendo apenas espaços.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "SM58",
                "    ",
            ]
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_duplicate_alias_same_case() -> None:
    """
    Deve detectar aliases duplicados.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "SM58",
                "SM58",
            ]
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    assert result.errors[0].message == "Alias duplicado no mesmo registro."


def test_validate_duplicate_alias_ignore_case() -> None:
    """
    Deve ignorar diferenças entre maiúsculas e minúsculas.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "SM58",
                "sm58",
            ]
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_duplicate_alias_ignore_spaces() -> None:
    """
    Deve ignorar espaços antes e depois do alias.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "SM58",
                "  SM58  ",
            ]
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_multiple_documents() -> None:
    """
    Deve validar corretamente uma lista de documentos.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "aliases": [
                    "SM58",
                    "Beta58",
                ]
            },
            {
                "aliases": [
                    "SM58",
                    "sm58",
                ]
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    assert result.errors[0].file == "[1]"


def test_validate_multiple_errors() -> None:
    """
    Deve registrar todos os erros encontrados.
    """
    validator = _validator()

    result = validator.validate(
        {
            "aliases": [
                "",
                10,
                "SM58",
                "sm58",
            ]
        }
    )

    assert not result.is_valid
    assert result.error_count == 3


def test_validate_empty_document() -> None:
    """
    Documento vazio deve ser considerado válido.
    """
    validator = _validator()

    result = validator.validate({})

    assert result.is_valid
    assert result.error_count == 0


def test_validate_empty_list() -> None:
    """
    Lista vazia deve ser considerada válida.
    """
    validator = _validator()

    result = validator.validate([])

    assert result.is_valid
    assert result.error_count == 0


def test_validate_path_raises_type_error(tmp_path) -> None:
    """
    Não deve aceitar objetos Path.
    """
    validator = _validator()

    with pytest.raises(TypeError):
        validator.validate(tmp_path / "aliases.json")


def test_multiple_validations_are_independent() -> None:
    """
    Cada validação deve iniciar com ValidationResult limpo.
    """
    validator = _validator()

    result1 = validator.validate(
        {
            "aliases": [
                "SM58",
                "sm58",
            ]
        }
    )

    assert result1.error_count == 1

    result2 = validator.validate(
        {
            "aliases": [
                "SM58",
                "Beta58",
            ]
        }
    )

    assert result2.is_valid
    assert result2.error_count == 0


