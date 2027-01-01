"""
Testes para EqualizationValidator.
"""

from equalization_diagnostic.validator import (
    EqualizationValidator,
)
from equalization_diagnostic.result import (
    EqualizationResult,
)


class DummyChannel:
    """
    Canal fictício utilizado nos testes.
    """

    pass


def test_validator_creation():
    """
    Deve criar o validator.
    """

    validator = EqualizationValidator()

    assert validator is not None


def test_validate_returns_result():
    """
    A validação deve retornar um
    EqualizationResult.
    """

    validator = EqualizationValidator()

    result = validator.validate(
        DummyChannel()
    )

    assert isinstance(
        result,
        EqualizationResult,
    )


def test_validator_has_analyzer():
    """
    O validator deve possuir um analyzer.
    """

    validator = EqualizationValidator()

    assert hasattr(
        validator,
        "analyzer",
    )


def test_validator_has_recommendation_engine():
    """
    O validator deve possuir um
    RecommendationEngine.
    """

    validator = EqualizationValidator()

    assert hasattr(
        validator,
        "recommendation_engine",
    )


def test_validate_without_exception():
    """
    A validação não deve lançar
    exceções.
    """

    validator = EqualizationValidator()

    result = validator.validate(
        DummyChannel()
    )

    assert result is not None


def test_validate_issue_count():
    """
    Um canal sem equalizador deve gerar
    exatamente uma inconsistência.
    """

    validator = EqualizationValidator()

    result = validator.validate(
        DummyChannel()
    )

    assert result.issue_count == 1


def test_validate_has_issues():
    """
    Um canal sem equalizador deve
    possuir inconsistências.
    """

    validator = EqualizationValidator()

    result = validator.validate(
        DummyChannel()
    )

    assert result.has_issues is True


