"""
Testes para EqualizationResult.
"""

from equalization_diagnostic.issue import (
    EqualizationIssue,
)
from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)
from equalization_diagnostic.result import (
    EqualizationResult,
)
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


def create_issue(
    severity: EqualizationSeverity,
) -> EqualizationIssue:
    return EqualizationIssue(
        title="Teste",
        description="Descrição",
        severity=severity,
        recommendation=(
            EqualizationRecommendation.NONE
        ),
    )


def test_result_creation():
    result = EqualizationResult()

    assert result.issue_count == 0
    assert result.issues == []
    assert result.has_issues is False
    assert (
        result.highest_severity
        == EqualizationSeverity.OK
    )


def test_add_issue():
    result = EqualizationResult()

    issue = create_issue(
        EqualizationSeverity.WARNING
    )

    result.add_issue(issue)

    assert result.issue_count == 1
    assert result.has_issues is True
    assert result.issues[0] is issue


def test_highest_severity_info():
    result = EqualizationResult()

    result.add_issue(
        create_issue(EqualizationSeverity.INFO)
    )

    assert (
        result.highest_severity
        == EqualizationSeverity.INFO
    )


def test_highest_severity_warning():
    result = EqualizationResult()

    result.add_issue(
        create_issue(EqualizationSeverity.INFO)
    )

    result.add_issue(
        create_issue(EqualizationSeverity.WARNING)
    )

    assert (
        result.highest_severity
        == EqualizationSeverity.WARNING
    )


def test_highest_severity_critical():
    result = EqualizationResult()

    result.add_issue(
        create_issue(EqualizationSeverity.INFO)
    )

    result.add_issue(
        create_issue(EqualizationSeverity.WARNING)
    )

    result.add_issue(
        create_issue(EqualizationSeverity.CRITICAL)
    )

    assert (
        result.highest_severity
        == EqualizationSeverity.CRITICAL
    )


def test_multiple_issues():
    result = EqualizationResult()

    result.add_issue(
        create_issue(EqualizationSeverity.INFO)
    )

    result.add_issue(
        create_issue(EqualizationSeverity.WARNING)
    )

    result.add_issue(
        create_issue(EqualizationSeverity.CRITICAL)
    )

    assert result.issue_count == 3
    assert len(result.issues) == 3
    assert result.has_issues is True


