"""
==========================================================
Audio Copilot 

test_base_validator.py

Testes unitários da classe BaseValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.channel_config import ChannelConfig
from ai.validators.base_validator import BaseValidator


class DummyValidator(BaseValidator):
    """
    Implementação simples utilizada apenas
    para testar a BaseValidator.
    """

    def validate(
        self,
        channel: ChannelConfig,
    ):
        return []


class TestBaseValidator:
    """
    Testes da BaseValidator.
    """

    def test_name(self):

        validator = DummyValidator()

        assert validator.name == "DummyValidator"

    def test_issue(self):

        validator = DummyValidator()

        issue = validator.issue(
            severity=ValidationSeverity.WARNING,
            problem="Problema",
            explanation="Explicação",
            suggestion="Sugestão",
            channel="CH 01",
            parameter="Gain",
            value=10,
            expected=20,
        )

        assert issue.validator == "DummyValidator"
        assert issue.severity == ValidationSeverity.WARNING
        assert issue.problem == "Problema"
        assert issue.explanation == "Explicação"
        assert issue.suggestion == "Sugestão"
        assert issue.channel == "CH 01"
        assert issue.parameter == "Gain"
        assert issue.value == 10
        assert issue.expected == 20

    def test_info(self):

        validator = DummyValidator()

        issue = validator.info(
            problem="Info",
            explanation="Explicação",
            suggestion="Sugestão",
        )

        assert issue.severity == ValidationSeverity.INFO
        assert issue.validator == "DummyValidator"

    def test_warning(self):

        validator = DummyValidator()

        issue = validator.warning(
            problem="Warning",
            explanation="Explicação",
            suggestion="Sugestão",
        )

        assert issue.severity == ValidationSeverity.WARNING
        assert issue.validator == "DummyValidator"

    def test_error(self):

        validator = DummyValidator()

        issue = validator.error(
            problem="Erro",
            explanation="Explicação",
            suggestion="Sugestão",
        )

        assert issue.severity == ValidationSeverity.ERROR
        assert issue.validator == "DummyValidator"

    def test_critical(self):

        validator = DummyValidator()

        issue = validator.critical(
            problem="Crítico",
            explanation="Explicação",
            suggestion="Sugestão",
        )

        assert issue.severity == ValidationSeverity.CRITICAL
        assert issue.validator == "DummyValidator"

    def test_issue_without_optional_fields(self):

        validator = DummyValidator()

        issue = validator.warning(
            problem="Teste",
            explanation="Explicação",
            suggestion="Sugestão",
        )

        assert issue.channel is None
        assert issue.parameter is None
        assert issue.value is None
        assert issue.expected is None

    def test_validate_returns_empty_list(self):

        validator = DummyValidator()

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        issues = validator.validate(channel)

        assert issues == []

    def test_name_property_is_read_only(self):

        validator = DummyValidator()

        assert isinstance(
            validator.name,
            str,
        )

        assert validator.name == "DummyValidator"



