"""
Testes do MonitorDestination.
"""

from monitoring.monitor_destination import (
    MonitorDestination,
)
from monitoring.monitor_destination_type import (
    MonitorDestinationType,
)


def create_destination() -> MonitorDestination:
    """
    Cria um destino padrão
    para os testes.
    """

    return MonitorDestination(
        name="Monitor Pastor",
        destination_type=(
            MonitorDestinationType.PASTOR_MONITOR
        ),
        priority=1,
        recommendation_profile=(
            "pastor"
        ),
        physical_output="Out 1",
        output_name="XLR 1",
        bus_name="Aux 1",
    )


def test_name() -> None:
    """
    Deve armazenar
    corretamente o nome.
    """

    destination = (
        create_destination()
    )

    assert (
        destination.name
        == "Monitor Pastor"
    )


def test_destination_type() -> None:
    """
    Deve armazenar
    corretamente o tipo.
    """

    destination = (
        create_destination()
    )

    assert (
        destination.destination_type
        == MonitorDestinationType.PASTOR_MONITOR
    )


def test_priority() -> None:
    """
    Deve armazenar
    corretamente a prioridade.
    """

    destination = (
        create_destination()
    )

    assert (
        destination.priority
        == 1
    )


def test_recommendation_profile() -> None:
    """
    Deve armazenar o
    RecommendationProfile.
    """

    destination = (
        create_destination()
    )

    assert (
        destination.recommendation_profile
        == "pastor"
    )


def test_physical_output() -> None:
    """
    Deve armazenar a
    saída física.
    """

    destination = (
        create_destination()
    )

    assert (
        destination.physical_output
        == "Out 1"
    )


def test_output_name() -> None:
    """
    Deve armazenar o
    nome da saída.
    """

    destination = (
        create_destination()
    )

    assert (
        destination.output_name
        == "XLR 1"
    )


def test_bus_name() -> None:
    """
    Deve armazenar o
    barramento associado.
    """

    destination = (
        create_destination()
    )

    assert (
        destination.bus_name
        == "Aux 1"
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    destination = (
        create_destination()
    )

    assert (
        destination
        is not None
    )



