"""
Audio Copilot 

Testes das classes de modelo do diagnóstico de compressão.
"""

from compression_diagnostic.issue import CompressionIssue
from compression_diagnostic.recommendation import (
    CompressionRecommendation,
)
from compression_diagnostic.result import CompressionResult
from compression_diagnostic.severity import (
    CompressionSeverity,
)


def create_issue():
    """
    Cria uma inconsistência fictícia para os testes.
    """

    return CompressionIssue(
        title="Threshold alto",
        description="O threshold está acima do recomendado.",
        severity=CompressionSeverity.WARNING,
        recommendation=CompressionRecommendation.ADJUST_THRESHOLD,
    )


def test_result_starts_empty():
    """
    Deve iniciar sem inconsistências.
    """

    result = CompressionResult()

    assert result.issue_count == 0
    assert not result.has_issues


def test_add_issue():
    """
    Deve adicionar uma inconsistência.
    """

    result = CompressionResult()

    result.add_issue(create_issue())

    assert result.issue_count == 1
    assert result.has_issues


def test_store_issue():
    """
    Deve armazenar corretamente a inconsistência.
    """

    issue = create_issue()

    result = CompressionResult()
    result.add_issue(issue)

    assert result.issues[0] == issue


def test_highest_severity_without_issues():
    """
    Sem inconsistências a severidade deve ser OK.
    """

    result = CompressionResult()

    assert result.highest_severity == CompressionSeverity.OK


def test_highest_severity():
    """
    Deve retornar a maior severidade encontrada.
    """

    result = CompressionResult()

    result.add_issue(
        CompressionIssue(
            title="Info",
            description="Teste",
            severity=CompressionSeverity.INFO,
            recommendation=CompressionRecommendation.NONE,
        )
    )

    result.add_issue(
        CompressionIssue(
            title="Warning",
            description="Teste",
            severity=CompressionSeverity.WARNING,
            recommendation=CompressionRecommendation.NONE,
        )
    )

    result.add_issue(
        CompressionIssue(
            title="Critical",
            description="Teste",
            severity=CompressionSeverity.CRITICAL,
            recommendation=CompressionRecommendation.NONE,
        )
    )

    assert result.highest_severity == CompressionSeverity.CRITICAL


def test_multiple_issues():
    """
    Deve contabilizar múltiplas inconsistências.
    """

    result = CompressionResult()

    result.add_issue(create_issue())
    result.add_issue(create_issue())
    result.add_issue(create_issue())

    assert result.issue_count == 3


