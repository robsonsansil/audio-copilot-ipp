"""
Testes para IntelligentRecommendationEngine.
"""

from equalization_diagnostic.intelligent_recommendation_engine import (
    IntelligentRecommendationEngine,
)
from equalization_diagnostic.issue import (
    EqualizationIssue,
)
from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)


def create_issue(
    recommendation,
):
    """
    Cria um Issue fictício
    para os testes.
    """

    return EqualizationIssue(
        title="Teste",
        description="Descrição",
        severity="Alta",
        recommendation=recommendation,
    )


def test_engine_creation():
    """
    Deve criar o
    IntelligentRecommendationEngine.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    assert engine is not None


def test_no_recommendations():
    """
    Sem problemas deve retornar
    apenas NONE.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    result = engine.generate([])

    assert len(result) == 1

    assert (
        result[0]
        == EqualizationRecommendation.NONE
    )


def test_single_recommendation():
    """
    Deve retornar uma
    recomendação.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    issues = [
        create_issue(
            EqualizationRecommendation.ENABLE_HPF
        )
    ]

    result = engine.generate(
        issues,
    )

    assert len(result) == 1

    assert (
        EqualizationRecommendation.ENABLE_HPF
        in result
    )


def test_multiple_recommendations():
    """
    Deve retornar múltiplas
    recomendações.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    issues = [
        create_issue(
            EqualizationRecommendation.ENABLE_HPF
        ),
        create_issue(
            EqualizationRecommendation.ENABLE_LPF
        ),
        create_issue(
            EqualizationRecommendation.ADJUST_LOW_GAIN
        ),
    ]

    result = engine.generate(
        issues,
    )

    assert len(result) == 3

    assert (
        EqualizationRecommendation.ENABLE_HPF
        in result
    )

    assert (
        EqualizationRecommendation.ENABLE_LPF
        in result
    )

    assert (
        EqualizationRecommendation.ADJUST_LOW_GAIN
        in result
    )


def test_duplicate_recommendations():
    """
    Não deve repetir
    recomendações iguais.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    issues = [
        create_issue(
            EqualizationRecommendation.ENABLE_HPF
        ),
        create_issue(
            EqualizationRecommendation.ENABLE_HPF
        ),
    ]

    result = engine.generate(
        issues,
    )

    assert len(result) == 1

    assert (
        result[0]
        == EqualizationRecommendation.ENABLE_HPF
    )


def test_none_not_returned_when_has_errors():
    """
    Havendo recomendações,
    NONE não deve aparecer.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    issues = [
        create_issue(
            EqualizationRecommendation.ENABLE_HPF
        )
    ]

    result = engine.generate(
        issues,
    )

    assert (
        EqualizationRecommendation.NONE
        not in result
    )


def test_ignore_none_recommendation():
    """
    Recomendações NONE
    devem ser ignoradas
    quando existirem outras.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    issues = [
        create_issue(
            EqualizationRecommendation.NONE
        ),
        create_issue(
            EqualizationRecommendation.ENABLE_HPF
        ),
    ]

    result = engine.generate(
        issues,
    )

    assert len(result) == 1

    assert (
        result[0]
        == EqualizationRecommendation.ENABLE_HPF
    )


def test_none_when_only_none_exists():
    """
    Se todos os problemas
    retornarem NONE,
    o resultado deve ser
    apenas NONE.
    """

    engine = (
        IntelligentRecommendationEngine()
    )

    issues = [
        create_issue(
            EqualizationRecommendation.NONE
        ),
    ]

    result = engine.generate(
        issues,
    )

    assert len(result) == 1

    assert (
        result[0]
        == EqualizationRecommendation.NONE
    )


