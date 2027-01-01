"""
Testes para DiagnosticReport.
"""

from equalization_diagnostic.diagnostic_report import (
    DiagnosticReport,
)


def test_report_creation():
    """
    Deve criar o DiagnosticReport.
    """

    report = DiagnosticReport()

    assert report is not None


def test_generate_empty_report():
    """
    Deve gerar um relatório
    sem problemas.
    """

    report = DiagnosticReport()

    result = report.generate()

    assert result["score"] == 100.0
    assert result["issues"] == []
    assert result["priorities"] == []
    assert result["recommendations"] == []


def test_generate_report_with_one_issue():
    """
    Deve gerar um relatório
    com um problema.
    """

    report = DiagnosticReport()

    result = report.generate(
        gain_ok=True,
        frequency_ok=True,
        q_ok=True,
        hpf_ok=False,
        lpf_ok=True,
        recommendations=[
            "Habilite o HPF.",
        ],
        issues=[
            "ENABLE_HPF",
        ],
    )

    assert result["score"] == 80.0
    assert len(result["issues"]) == 1
    assert len(result["priorities"]) == 1
    assert len(result["recommendations"]) == 1
    assert result["priorities"][0] == "Alta"


def test_generate_report_with_multiple_issues():
    """
    Deve gerar um relatório
    com vários problemas.
    """

    report = DiagnosticReport()

    result = report.generate(
        gain_ok=False,
        frequency_ok=False,
        q_ok=True,
        hpf_ok=False,
        lpf_ok=True,
        recommendations=[
            "Ajuste o ganho.",
            "Ajuste a frequência.",
            "Habilite o HPF.",
        ],
        issues=[
            "ADJUST_LOW_GAIN",
            "ADJUST_HIGH_GAIN",
            "ENABLE_HPF",
        ],
    )

    assert result["score"] == 40.0
    assert len(result["issues"]) == 3
    assert len(result["priorities"]) == 3
    assert len(result["recommendations"]) == 3


def test_report_contains_summary():
    """
    Deve conter
    um resumo executivo.
    """

    report = DiagnosticReport()

    result = report.generate()

    assert "summary" in result
    assert isinstance(
        result["summary"],
        str,
    )


def test_report_contains_score():
    """
    Deve conter
    o score.
    """

    report = DiagnosticReport()

    result = report.generate(
        gain_ok=True,
        frequency_ok=True,
        q_ok=False,
        hpf_ok=False,
        lpf_ok=True,
    )

    assert result["score"] == 60.0


def test_report_contains_priorities():
    """
    Deve conter
    a lista de prioridades.
    """

    report = DiagnosticReport()

    result = report.generate(
        recommendations=[
            "Habilite o equalizador.",
        ],
        issues=[
            "ENABLE_EQUALIZER",
        ],
    )

    assert isinstance(
        result["priorities"],
        list,
    )


def test_report_contains_recommendations():
    """
    Deve conter
    a lista de recomendações.
    """

    report = DiagnosticReport()

    recommendations = [
        "Ajuste o ganho da banda High.",
    ]

    result = report.generate(
        recommendations=recommendations,
        issues=[
            "ADJUST_HIGH_GAIN",
        ],
    )

    assert (
        result["recommendations"]
        == recommendations
    )


def test_report_contains_issues():
    """
    Deve conter
    a lista de problemas.
    """

    report = DiagnosticReport()

    issues = [
        "ENABLE_LPF",
    ]

    result = report.generate(
        issues=issues,
    )

    assert result["issues"] == issues


def test_report_returns_dictionary():
    """
    Deve retornar
    um dicionário.
    """

    report = DiagnosticReport()

    result = report.generate()

    assert isinstance(
        result,
        dict,
    )


