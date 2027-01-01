"""
Testes do AssistanceProbabilityCalculator.
"""

from live_audio_intelligence.assistances.assistance_probability_calculator import (
    AssistanceProbabilityCalculator,
)
from live_audio_intelligence.models.confidence_score import ConfidenceScore
from live_audio_intelligence.models.context import Context


def create_context() -> Context:
    """
    Cria um contexto utilizado pelos testes.
    """

    return Context(
        context_type="worship",
        confidence=0.95,
    )


def test_create_probability_calculator() -> None:
    """
    Deve criar um AssistanceProbabilityCalculator.
    """

    calculator = AssistanceProbabilityCalculator()

    assert isinstance(
        calculator,
        AssistanceProbabilityCalculator,
    )


def test_calculate_returns_confidence_score() -> None:
    """
    Deve retornar um ConfidenceScore.
    """

    calculator = AssistanceProbabilityCalculator()

    result = calculator.calculate(create_context())

    assert isinstance(result, ConfidenceScore)


def test_score_matches_context_confidence() -> None:
    """
    O score deve ser igual ao nível de confiança do contexto.
    """

    calculator = AssistanceProbabilityCalculator()

    result = calculator.calculate(create_context())

    assert result.score == 0.95


def test_context_is_registered_as_evidence() -> None:
    """
    Deve registrar o contexto nas evidências.
    """

    calculator = AssistanceProbabilityCalculator()

    result = calculator.calculate(create_context())

    assert result.evidences["context"] == 0.95


def test_context_metadata_is_preserved() -> None:
    """
    Deve armazenar o tipo do contexto no metadata.
    """

    calculator = AssistanceProbabilityCalculator()

    result = calculator.calculate(create_context())

    assert result.metadata["context"] == "worship"


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """

    calculator = AssistanceProbabilityCalculator()

    assert repr(calculator) == "AssistanceProbabilityCalculator()"


