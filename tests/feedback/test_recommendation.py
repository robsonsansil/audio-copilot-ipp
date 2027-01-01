"""
Audio Copilot 

Testes da classe Recommendation.
"""

from feedback.recommendation import Recommendation


def test_create_recommendation():
    """
    Deve criar uma recomendação corretamente.
    """

    recommendation = Recommendation(
        title="Reduzir ganho",
        description="Reduza o ganho em aproximadamente 3 dB.",
    )

    assert recommendation.title == "Reduzir ganho"
    assert (
        recommendation.description
        == "Reduza o ganho em aproximadamente 3 dB."
    )


def test_title_is_string():
    """
    O título deve ser armazenado corretamente.
    """

    recommendation = Recommendation(
        title="HPF",
        description="Ative o HPF.",
    )

    assert isinstance(
        recommendation.title,
        str,
    )


def test_description_is_string():
    """
    A descrição deve ser armazenada corretamente.
    """

    recommendation = Recommendation(
        title="EQ",
        description="Atenue 250 Hz.",
    )

    assert isinstance(
        recommendation.description,
        str,
    )


def test_empty_title():
    """
    Deve permitir título vazio.
    """

    recommendation = Recommendation(
        title="",
        description="Descrição.",
    )

    assert recommendation.title == ""


def test_empty_description():
    """
    Deve permitir descrição vazia.
    """

    recommendation = Recommendation(
        title="Teste",
        description="",
    )

    assert recommendation.description == ""


def test_two_recommendations_are_equal():
    """
    Recomendações iguais devem ser equivalentes.
    """

    recommendation1 = Recommendation(
        title="HPF",
        description="Ative o HPF.",
    )

    recommendation2 = Recommendation(
        title="HPF",
        description="Ative o HPF.",
    )

    assert recommendation1 == recommendation2



