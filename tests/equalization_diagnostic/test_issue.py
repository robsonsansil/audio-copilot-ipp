"""
Testes para EqualizationIssue.
"""

from equalization_diagnostic.issue import (
    EqualizationIssue,
)
from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


def create_issue() -> EqualizationIssue:
    return EqualizationIssue(
        title="HPF incorreto",
        description="O HPF está desabilitado.",
        severity=EqualizationSeverity.WARNING,
        recommendation=(
            EqualizationRecommendation.ENABLE_HPF
        ),
        current_value=False,
        expected_value=True,
    )


def test_issue_creation():
    issue = create_issue()

    assert issue.title == "HPF incorreto"
    assert (
        issue.description
        == "O HPF está desabilitado."
    )
    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )
    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_HPF
    )


def test_current_value():
    issue = create_issue()

    assert issue.current_value is False


def test_expected_value():
    issue = create_issue()

    assert issue.expected_value is True


def test_string_representation():
    issue = create_issue()

    assert str(issue) == (
        "[WARNING] HPF incorreto: "
        "O HPF está desabilitado."
    )


def test_optional_values():
    issue = EqualizationIssue(
        title="Teste",
        description="Descrição",
        severity=EqualizationSeverity.INFO,
        recommendation=(
            EqualizationRecommendation.NONE
        ),
    )

    assert issue.current_value is None
    assert issue.expected_value is None


