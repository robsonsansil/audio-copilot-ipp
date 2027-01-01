"""
Audio Copilot 

Testes da classe GeneralDiagnostic.
"""

from equalization_diagnostic.general_diagnostic import (
    GeneralDiagnostic,
)


class DummyChannel:
    """
    Canal fictício utilizado
    para os testes.
    """

    equalizer = None


def test_general_diagnostic_creation():
    """
    Deve criar o diagnóstico geral.
    """

    diagnostic = GeneralDiagnostic()

    assert diagnostic is not None


def test_contains_analyzer():
    """
    Deve possuir um EqualizationAnalyzer.
    """

    diagnostic = GeneralDiagnostic()

    assert diagnostic.analyzer is not None


def test_contains_profile_comparator():
    """
    Deve possuir um ProfileComparator.
    """

    diagnostic = GeneralDiagnostic()

    assert diagnostic.profile_comparator is not None


def test_contains_parameter_comparator():
    """
    Deve possuir um ParameterComparator.
    """

    diagnostic = GeneralDiagnostic()

    assert diagnostic.parameter_comparator is not None


def test_contains_recommendation_engine():
    """
    Deve possuir um
    IntelligentRecommendationEngine.
    """

    diagnostic = GeneralDiagnostic()

    assert (
        diagnostic.recommendation_engine
        is not None
    )


def test_contains_conformity_score():
    """
    Deve possuir um ConformityScore.
    """

    diagnostic = GeneralDiagnostic()

    assert (
        diagnostic.conformity_score
        is not None
    )


def test_contains_executive_summary():
    """
    Deve possuir um ExecutiveSummary.
    """

    diagnostic = GeneralDiagnostic()

    assert (
        diagnostic.executive_summary
        is not None
    )


def test_contains_issue_prioritizer():
    """
    Deve possuir um IssuePrioritizer.
    """

    diagnostic = GeneralDiagnostic()

    assert (
        diagnostic.issue_prioritizer
        is not None
    )


def test_contains_diagnostic_report():
    """
    Deve possuir um DiagnosticReport.
    """

    diagnostic = GeneralDiagnostic()

    assert (
        diagnostic.diagnostic_report
        is not None
    )


def test_analyze_returns_dictionary():
    """
    Deve retornar um dicionário.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert isinstance(result, dict)


def test_analyze_contains_analysis():
    """
    Deve conter a análise.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "analysis" in result


def test_analyze_contains_profile_name():
    """
    Deve conter o nome do perfil.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "profile_name" in result


def test_analyze_contains_profile():
    """
    Deve conter o perfil.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "profile" in result


def test_analyze_contains_issues():
    """
    Deve conter a lista de
    problemas encontrados.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "issues" in result


def test_issues_is_list():
    """
    Issues deve ser uma lista.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert isinstance(
        result["issues"],
        list,
    )


def test_issues_has_one_item():
    """
    DummyChannel não possui
    equalizador, portanto deve
    existir um problema.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert len(result["issues"]) == 1


def test_issue_contains_title():
    """
    O problema deve possuir título.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    issue = result["issues"][0]

    assert "title" in issue


def test_issue_contains_description():
    """
    O problema deve possuir
    descrição.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    issue = result["issues"][0]

    assert "description" in issue


def test_issue_contains_severity():
    """
    O problema deve possuir
    severidade.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    issue = result["issues"][0]

    assert "severity" in issue


def test_issue_contains_recommendation():
    """
    O problema deve possuir
    recomendação.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    issue = result["issues"][0]

    assert "recommendation" in issue


def test_analyze_contains_recommendations():
    """
    Deve conter recomendações.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "recommendations" in result


def test_analyze_contains_score():
    """
    Deve conter o score.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "score" in result

    assert isinstance(
        result["score"],
        float,
    )


def test_analyze_contains_summary():
    """
    Deve conter o resumo.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "summary" in result

    assert isinstance(
        result["summary"],
        str,
    )


def test_analyze_contains_priorities():
    """
    Deve conter as prioridades.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "priorities" in result


def test_analyze_contains_report():
    """
    Deve conter o relatório.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "report" in result

    assert isinstance(
        result["report"],
        dict,
    )


def test_profile_name_is_preserved():
    """
    Deve manter o nome do
    perfil informado.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="speech",
    )

    assert (
        result["profile_name"]
        == "speech"
    )


def test_recommendations_is_list():
    """
    Recomendações devem ser
    uma lista.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert isinstance(
        result["recommendations"],
        list,
    )


def test_priorities_is_list():
    """
    Prioridades devem ser
    uma lista.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert isinstance(
        result["priorities"],
        list,
    )


def test_priorities_has_one_item():
    """
    Deve existir uma prioridade
    para cada problema encontrado.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert (
        len(result["priorities"])
        == 1
    )


def test_priority_is_critical():
    """
    ENABLE_EQUALIZER deve gerar
    prioridade Crítica.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert (
        result["priorities"][0]
        == "Crítica"
    )


def test_recommendations_has_one_item():
    """
    Deve existir uma recomendação
    para cada problema encontrado.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert (
        len(result["recommendations"])
        == 1
    )


def test_recommendation_is_string():
    """
    A recomendação deve ser texto.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert isinstance(
        result["recommendations"][0],
        str,
    )


def test_recommendation_contains_enable_equalizer():
    """
    Deve recomendar habilitar
    o equalizador.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert (
        "Habilite o equalizador"
        in result["recommendations"][0]
    )


def test_recommendations_matches_issues():
    """
    Deve existir uma recomendação
    para cada problema encontrado.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert len(
        result["recommendations"]
    ) == len(
        result["issues"]
    )


def test_summary_contains_score():
    """
    O resumo deve conter
    o score calculado.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert (
        "Score de conformidade"
        in result["summary"]
    )


def test_report_contains_score():
    """
    O relatório deve conter
    o score calculado.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "score" in result["report"]


def test_report_contains_summary():
    """
    O relatório deve conter
    o resumo executivo.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "summary" in result["report"]


def test_report_contains_priorities():
    """
    O relatório deve conter
    as prioridades.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "priorities" in result["report"]


def test_report_contains_recommendations():
    """
    O relatório deve conter
    as recomendações.
    """

    diagnostic = GeneralDiagnostic()

    result = diagnostic.analyze(
        channel=DummyChannel(),
        profile_name="vocal",
    )

    assert "recommendations" in result["report"]


