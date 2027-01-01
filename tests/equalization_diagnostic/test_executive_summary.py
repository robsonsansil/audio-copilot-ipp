"""
Testes para ExecutiveSummary.
"""

from equalization_diagnostic.executive_summary import (
    ExecutiveSummary,
)


def test_summary_creation():
    """
    Deve criar o ExecutiveSummary.
    """

    summary = ExecutiveSummary()

    assert summary is not None


def test_summary_without_recommendations():
    """
    Deve gerar um resumo sem
    recomendações.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=100.0,
        recommendations=[],
    )

    assert "100.00%" in result
    assert "Excelente." in result
    assert (
        "Nenhuma recomendação necessária."
        in result
    )


def test_summary_with_one_recommendation():
    """
    Deve gerar um resumo com
    uma recomendação.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=80.0,
        recommendations=[
            "Ajuste o ganho da banda Low."
        ],
    )

    assert "80.00%" in result
    assert "Bom." in result
    assert (
        "Ajuste o ganho da banda Low."
        in result
    )


def test_summary_with_multiple_recommendations():
    """
    Deve gerar um resumo com
    várias recomendações.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=60.0,
        recommendations=[
            "Ajuste o ganho da banda Low.",
            "Ajuste a frequência da banda Low.",
            "Habilite o HPF.",
        ],
    )

    assert "60.00%" in result
    assert "Regular." in result
    assert (
        "Ajuste o ganho da banda Low."
        in result
    )
    assert (
        "Ajuste a frequência da banda Low."
        in result
    )
    assert (
        "Habilite o HPF."
        in result
    )


def test_summary_needs_attention():
    """
    Deve indicar que o canal
    necessita atenção.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=40.0,
        recommendations=[
            "Revise toda a equalização.",
        ],
    )

    assert "40.00%" in result
    assert "Necessita atenção." in result


def test_summary_contains_score():
    """
    O resumo deve conter
    o score calculado.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=92.5,
        recommendations=[],
    )

    assert "92.50%" in result


def test_summary_contains_status():
    """
    O resumo deve conter
    um status.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=75.0,
        recommendations=[],
    )

    assert "Status:" in result


def test_summary_contains_recommendation_title():
    """
    Deve conter o título
    da seção de recomendações.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=85.0,
        recommendations=[
            "Teste",
        ],
    )

    assert "Recomendações:" in result


def test_summary_returns_string():
    """
    O retorno deve ser
    uma string.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=100.0,
        recommendations=[],
    )

    assert isinstance(result, str)


def test_summary_not_empty():
    """
    O resumo nunca deve
    ser vazio.
    """

    summary = ExecutiveSummary()

    result = summary.generate(
        score=100.0,
        recommendations=[],
    )

    assert len(result) > 0
    


