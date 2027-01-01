"""
Testes da classe ValidationError.
"""

from __future__ import annotations

from knowledge_engine.validators.validation_error import ValidationError


def test_create_validation_error() -> None:
    """
    Deve criar corretamente um ValidationError.
    """
    error = ValidationError(
        validator="SchemaValidator",
        file="microphones.json",
        field="brand",
        message="Campo obrigatório ausente.",
        value=None,
    )

    assert error.validator == "SchemaValidator"
    assert error.file == "microphones.json"
    assert error.field == "brand"
    assert error.message == "Campo obrigatório ausente."
    assert error.value is None


def test_to_dict() -> None:
    """
    Deve converter o erro para dicionário.
    """
    error = ValidationError(
        validator="UUIDValidator",
        file="speakers.json",
        field="id",
        message="UUID inválido.",
        value="123",
    )

    data = error.to_dict()

    assert data == {
        "validator": "UUIDValidator",
        "file": "speakers.json",
        "field": "id",
        "message": "UUID inválido.",
        "value": "123",
    }


def test_string_representation_without_value() -> None:
    """
    Deve gerar uma representação textual sem informar o valor.
    """
    error = ValidationError(
        validator="TypeValidator",
        file="consoles.json",
        field="channels",
        message="Tipo inválido.",
    )

    assert (
        str(error)
        == "[TypeValidator] consoles.json:channels -> Tipo inválido."
    )


def test_string_representation_with_value() -> None:
    """
    Deve gerar uma representação textual informando o valor inválido.
    """
    error = ValidationError(
        validator="TypeValidator",
        file="consoles.json",
        field="channels",
        message="Tipo inválido.",
        value="dezesseis",
    )

    assert (
        str(error)
        == "[TypeValidator] consoles.json:channels -> Tipo inválido. (value='dezesseis')"
    )


def test_validation_error_is_immutable() -> None:
    """
    A classe deve ser imutável (frozen dataclass).
    """
    error = ValidationError(
        validator="SchemaValidator",
        file="microphones.json",
        field="brand",
        message="Erro.",
    )

    try:
        error.message = "Novo erro"
        assert False, "A instância deveria ser imutável."
    except AttributeError:
        assert True


def test_equal_objects() -> None:
    """
    Dois objetos com os mesmos dados devem ser iguais.
    """
    error1 = ValidationError(
        validator="SchemaValidator",
        file="microphones.json",
        field="brand",
        message="Erro.",
    )

    error2 = ValidationError(
        validator="SchemaValidator",
        file="microphones.json",
        field="brand",
        message="Erro.",
    )

    assert error1 == error2


def test_different_objects() -> None:
    """
    Objetos diferentes não devem ser iguais.
    """
    error1 = ValidationError(
        validator="SchemaValidator",
        file="microphones.json",
        field="brand",
        message="Erro.",
    )

    error2 = ValidationError(
        validator="UUIDValidator",
        file="microphones.json",
        field="id",
        message="UUID inválido.",
    )

    assert error1 != error2


