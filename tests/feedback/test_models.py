"""
Audio Copilot 

Testes dos modelos de Feedback.
"""

from feedback.frequency import Frequency
from feedback.recommendation import Recommendation
from feedback.result import FeedbackResult
from feedback.risk import Risk
from feedback.severity import Severity


def test_result_default_values():
    """
    O resultado deve iniciar com valores padrão.
    """

    result = FeedbackResult()

    assert result.risk == Risk.LOW
    assert result.severity == Severity.LOW
    assert result.frequency is None
    assert result.total_recommendations == 0


def test_add_recommendation():
    """
    Deve adicionar uma recomendação.
    """

    result = FeedbackResult()

    result.add_recommendation(
        Recommendation(
            title="HPF",
            description="Ative o HPF.",
        )
    )

    assert result.total_recommendations == 1


def test_has_recommendations():
    """
    Deve indicar quando existem recomendações.
    """

    result = FeedbackResult()

    result.add_recommendation(
        Recommendation(
            title="EQ",
            description="Reduza 315 Hz.",
        )
    )

    assert result.has_recommendations


def test_clear_result():
    """
    Deve limpar o resultado.
    """

    result = FeedbackResult()

    result.risk = Risk.HIGH
    result.severity = Severity.SEVERE
    result.frequency = Frequency(315)

    result.add_recommendation(
        Recommendation(
            title="Ganho",
            description="Reduza o ganho.",
        )
    )

    result.clear()

    assert result.risk == Risk.LOW
    assert result.severity == Severity.LOW
    assert result.frequency is None
    assert result.total_recommendations == 0


def test_change_risk():
    """
    Deve permitir alterar o risco.
    """

    result = FeedbackResult()

    result.risk = Risk.CRITICAL

    assert result.risk == Risk.CRITICAL


def test_change_severity():
    """
    Deve permitir alterar a severidade.
    """

    result = FeedbackResult()

    result.severity = Severity.EXTREME

    assert result.severity == Severity.EXTREME


def test_change_frequency():
    """
    Deve permitir definir uma frequência.
    """

    result = FeedbackResult()

    result.frequency = Frequency(250)

    assert result.frequency.hertz == 250


def test_multiple_recommendations():
    """
    Deve armazenar múltiplas recomendações.
    """

    result = FeedbackResult()

    result.add_recommendation(
        Recommendation(
            title="HPF",
            description="Ative o HPF.",
        )
    )

    result.add_recommendation(
        Recommendation(
            title="EQ",
            description="Reduza 315 Hz.",
        )
    )

    assert result.total_recommendations == 2



