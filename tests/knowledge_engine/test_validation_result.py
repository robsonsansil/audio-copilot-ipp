"""
Testes da classe ValidationResult.
"""

from __future__ import annotations

from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


def _error(message: str = "Erro") -> ValidationError:
    """
    Cria um ValidationError para reutilização nos testes.
    """
    return ValidationError(
        validator="SchemaValidator",
        file="microphones.json",
        field="brand",
        message=message,
    )


def test_empty_result_is_valid() -> None:
    """
    Um resultado vazio deve ser considerado válido.
    """
    result = ValidationResult()

    assert result.is_valid is True
    assert result.error_count == 0
    assert len(result) == 0
    assert bool(result) is True


def test_add_error() -> None:
    """
    Deve adicionar um erro ao resultado.
    """
    result = ValidationResult()

    result.add(_error())

    assert result.is_valid is False
    assert result.error_count == 1
    assert len(result) == 1


def test_extend_errors() -> None:
    """
    Deve adicionar vários erros de uma única vez.
    """
    result = ValidationResult()

    result.extend([
        _error("Erro 1"),
        _error("Erro 2"),
        _error("Erro 3"),
    ])

    assert result.error_count == 3
    assert result.is_valid is False


def test_clear_errors() -> None:
    """
    Deve remover todos os erros.
    """
    result = ValidationResult()

    result.add(_error())
    result.add(_error())

    result.clear()

    assert result.is_valid is True
    assert result.error_count == 0
    assert len(result) == 0


def test_to_dict() -> None:
    """
    Deve converter corretamente para dicionário.
    """
    result = ValidationResult()

    result.add(_error())

    data = result.to_dict()

    assert data["is_valid"] is False
    assert data["error_count"] == 1
    assert len(data["errors"]) == 1
    assert data["errors"][0]["validator"] == "SchemaValidator"


def test_bool_returns_false_when_has_errors() -> None:
    """
    Deve retornar False quando houver erros.
    """
    result = ValidationResult()

    result.add(_error())

    assert bool(result) is False


def test_iter_returns_errors() -> None:
    """
    Deve permitir iterar diretamente sobre os erros.
    """
    result = ValidationResult()

    result.add(_error("Erro A"))
    result.add(_error("Erro B"))

    messages = [error.message for error in result]

    assert messages == [
        "Erro A",
        "Erro B",
    ]


def test_string_representation_valid() -> None:
    """
    Deve representar corretamente um resultado válido.
    """
    result = ValidationResult()

    assert str(result) == "ValidationResult(valid=True, errors=0)"


def test_string_representation_invalid() -> None:
    """
    Deve representar corretamente um resultado inválido.
    """
    result = ValidationResult()

    result.add(_error())

    assert str(result) == "ValidationResult(valid=False, errors=1)"


