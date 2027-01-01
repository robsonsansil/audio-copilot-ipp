"""
Audio Copilot 

Testes da classe CompressionIssue.
"""

from compression_diagnostic.issue import CompressionIssue
from compression_diagnostic.recommendation import (
    CompressionRecommendation,
)
from compression_diagnostic.severity import (
    CompressionSeverity,
)


def test_create_issue():
    """
    Deve criar corretamente uma inconsistência.
    """

    issue = CompressionIssue(
        title="Threshold alto",
        description="O threshold está muito elevado.",
        severity=CompressionSeverity.WARNING,
        recommendation=CompressionRecommendation.ADJUST_THRESHOLD,
    )

    assert issue.title == "Threshold alto"
    assert issue.description == "O threshold está muito elevado."
    assert issue.severity == CompressionSeverity.WARNING
    assert (
        issue.recommendation
        == CompressionRecommendation.ADJUST_THRESHOLD
    )


def test_issue_string():
    """
    Deve gerar uma representação textual da inconsistência.
    """

    issue = CompressionIssue(
        title="Ratio inválido",
        description="Ratio acima do recomendado.",
        severity=CompressionSeverity.CRITICAL,
        recommendation=CompressionRecommendation.ADJUST_RATIO,
    )

    text = str(issue)

    assert "CRITICAL" in text
    assert "Ratio inválido" in text
    assert "Ratio acima do recomendado." in text


def test_issue_with_info():
    """
    Deve aceitar severidade INFO.
    """

    issue = CompressionIssue(
        title="Compressor desligado",
        description="O compressor está em bypass.",
        severity=CompressionSeverity.INFO,
        recommendation=CompressionRecommendation.ENABLE_COMPRESSOR,
    )

    assert issue.severity == CompressionSeverity.INFO


def test_issue_with_ok_recommendation():
    """
    Deve aceitar recomendação NONE.
    """

    issue = CompressionIssue(
        title="Sem problemas",
        description="Nenhuma inconsistência encontrada.",
        severity=CompressionSeverity.OK,
        recommendation=CompressionRecommendation.NONE,
    )

    assert (
        issue.recommendation
        == CompressionRecommendation.NONE
    )


def test_issue_dataclass_fields():
    """
    Deve manter corretamente todos os atributos.
    """

    issue = CompressionIssue(
        title="Attack",
        description="Attack não configurado.",
        severity=CompressionSeverity.WARNING,
        recommendation=CompressionRecommendation.ADJUST_ATTACK,
    )

    assert issue.title == "Attack"
    assert issue.description == "Attack não configurado."
    assert issue.severity is CompressionSeverity.WARNING
    assert (
        issue.recommendation
        is CompressionRecommendation.ADJUST_ATTACK
    )


