"""
Testes da classe DuplicateValidator.
"""

from __future__ import annotations

import pytest

from knowledge_engine.validators.duplicate_validator import DuplicateValidator


def _validator() -> DuplicateValidator:
    """
    Cria um DuplicateValidator utilizando id como chave.
    """
    return DuplicateValidator(["id"])


def test_constructor() -> None:
    """
    Deve armazenar corretamente os campos utilizados na comparação.
    """
    validator = _validator()

    assert validator.key_fields == ["id"]


def test_constructor_requires_key_fields() -> None:
    """
    Deve exigir ao menos um campo de comparação.
    """
    with pytest.raises(ValueError):
        DuplicateValidator([])


def test_validate_unique_documents() -> None:
    """
    Não deve gerar erro quando não houver duplicidade.
    """
    validator = _validator()

    result = validator.validate(
        [
            {"id": "001"},
            {"id": "002"},
            {"id": "003"},
        ]
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_duplicate_id() -> None:
    """
    Deve detectar IDs duplicados.
    """
    validator = _validator()

    result = validator.validate(
        [
            {"id": "001"},
            {"id": "002"},
            {"id": "001"},
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.validator == "DuplicateValidator"
    assert error.field == "id"
    assert error.file == "[2]"


def test_validate_multiple_duplicates() -> None:
    """
    Deve registrar todos os registros duplicados.
    """
    validator = _validator()

    result = validator.validate(
        [
            {"id": "001"},
            {"id": "002"},
            {"id": "001"},
            {"id": "003"},
            {"id": "002"},
        ]
    )

    assert not result.is_valid
    assert result.error_count == 2


def test_validate_composite_key() -> None:
    """
    Deve suportar chave composta.
    """
    validator = DuplicateValidator(
        [
            "brand",
            "model",
        ]
    )

    result = validator.validate(
        [
            {
                "brand": "Shure",
                "model": "SM58",
            },
            {
                "brand": "AKG",
                "model": "D5",
            },
            {
                "brand": "Shure",
                "model": "SM58",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_ignore_case() -> None:
    """
    Deve ignorar diferenças entre maiúsculas e minúsculas.
    """
    validator = DuplicateValidator(
        [
            "brand",
            "model",
        ]
    )

    result = validator.validate(
        [
            {
                "brand": "Shure",
                "model": "SM58",
            },
            {
                "brand": "shure",
                "model": "sm58",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_ignore_spaces() -> None:
    """
    Deve ignorar espaços nas extremidades.
    """
    validator = DuplicateValidator(
        [
            "brand",
            "model",
        ]
    )

    result = validator.validate(
        [
            {
                "brand": "Shure",
                "model": "SM58",
            },
            {
                "brand": " Shure ",
                "model": " SM58 ",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_missing_key_field() -> None:
    """
    Registros sem todos os campos da chave devem ser ignorados.
    """
    validator = DuplicateValidator(
        [
            "brand",
            "model",
        ]
    )

    result = validator.validate(
        [
            {
                "brand": "Shure",
            },
            {
                "brand": "Shure",
                "model": "SM58",
            },
        ]
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_single_document() -> None:
    """
    Deve aceitar um único documento.
    """
    validator = _validator()

    result = validator.validate(
        {
            "id": "001",
        }
    )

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
        validator.validate(tmp_path / "microphones.json")


def test_multiple_validations_are_independent() -> None:
    """
    Cada validação deve iniciar com ValidationResult limpo.
    """
    validator = _validator()

    result1 = validator.validate(
        [
            {"id": "001"},
            {"id": "001"},
        ]
    )

    assert result1.error_count == 1

    result2 = validator.validate(
        [
            {"id": "001"},
            {"id": "002"},
        ]
    )

    assert result2.is_valid
    assert result2.error_count == 0


